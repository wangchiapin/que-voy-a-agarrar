import sys, os
from common import *
THREE=open(os.path.join(os.path.dirname(__file__),'..','node_modules/three/build/three.min.js')).read()
import common
_r=common.route
def route2(r):
    if 'three.min.js' in r.request.url: return r.fulfill(status=200,content_type='application/javascript',body=THREE)
    return _r(r)
common.route=route2
views={'start':None,'front':(5.6,9.3,.42,-.08,0),'inside':(4.5,7.7,0,-.18,0),'counter':(4.2,4.0,0,-.5,0),'counterL':(2.2,3.9,0,-.55,0),
 'kitchen':(8.0,2.0,1.45,-.3,0),'t1':(1.6,5.6,0,-.7,0),'t2':(4.5,5.6,0,-.7,0),'t3':(7.0,5.6,0,-.7,0),'east':(4.5,5.4,-1.57,-.02,0),'west':(5,5.4,1.57,-.02,0),'street':(4.5,6.5,3.14,-.15,0)}
os.makedirs('/tmp/shots',exist_ok=True)
with sync_playwright() as p:
    b,pg,errs=common.open_page(p,width=390,height=780)
    pg.screenshot(path='/tmp/shots/start.png')
    pg.click('#go')
    for n,v in views.items():
        if not v: continue
        pg.evaluate('v=>{const c=__casa;Object.assign(c.P,{x:v[0],z:v[1],yaw:v[2],pitch:v[3],floor:v[4],h:v[4]*3});c.render()}',list(v))
        pg.wait_for_timeout(250); pg.screenshot(path=f'/tmp/shots/{n}.png')
    print(errs); b.close()

# 近看桌面上的小東西
