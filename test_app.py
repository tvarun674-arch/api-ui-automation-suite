import threading,pytest,requests
from flask import Flask,jsonify
from werkzeug.serving import make_server
from selenium import webdriver
from selenium.webdriver.common.by import By
app=Flask(__name__)
@app.get('/api/products')
def products(): return jsonify([{'name':'Demo product','price':100}])
@app.get('/')
def home(): return '<h1>Demo product</h1><p>100</p>'
@pytest.fixture(scope='module')
def url():
    server=make_server('127.0.0.1',0,app,threaded=True);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    yield f'http://127.0.0.1:{server.server_port}'
    server.shutdown();thread.join()
def test_api(url):
    r=requests.get(url+'/api/products',timeout=15);assert r.status_code==200;assert r.json()[0]['price']==100
def test_ui_matches_api(url):
    o=webdriver.ChromeOptions();o.add_argument('--headless');o.add_argument('--no-sandbox');d=webdriver.Chrome(options=o)
    try:
        d.get(url);assert d.find_element(By.TAG_NAME,'h1').text==requests.get(url+'/api/products',timeout=5).json()[0]['name']
    finally:d.quit()
