import sys, os
from common import *
THREE=open(os.path.join(os.path.dirname(__file__),'..','node_modules/three/build/three.min.js')).read()
import common
_r=common.route
def route2(r):
    if 'three.min.js' in r.request.url: return r.fulfill(status=200,content_type='application/javascript',body=THREE)
    return _r(r)
common.route=route2
views={'start':None,'living':(5.5,9.2,0.75,-.22,0),'kitchen':(10.4,4.3,-.7,-.2,0),'dining':(10,9.4,-.9,-.3,0),'stairs':(8,7.6,0,.12,0),
 'master':(5.8,9,1.0,-.25,1),'bath':(2.3,3.7,.55,-.4,1),'study':(4.2,3.4,-.6,-.2,1),'kid':(10,4.2,-.75,-.3,1),'balcony':(10,6,-2.5,-.2,1),'hall2':(9,9,.15,-.2,1),'table':(11.8,9.1,0,-.55,0),'counter':(12,1.7,0,-.55,0),'desk':(5.3,2.2,0,-.45,1),'tvs':(3,5.7,0,-.55,0),'basin':(2.0,2.0,-1.57,-.55,1),'kidfloor':(11.7,4.6,0,-.6,1),'sofa':(3.6,6.0,3.14,-.45,0),'entry':(8.0,7.0,3.5,-.3,0),'fridge':(11.6,4.0,-1.75,-.2,0),'kidwall':(11.9,3.2,0,-.1,1)}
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
