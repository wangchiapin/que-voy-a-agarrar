import sys, os
from common import *
THREE=open(os.path.join(os.path.dirname(__file__),'..','node_modules/three/build/three.min.js')).read()
import common
_r=common.route
def route2(r):
    if 'three.min.js' in r.request.url: return r.fulfill(status=200,content_type='application/javascript',body=THREE)
    return _r(r)
common.route=route2
views={'start':None,'door':(5,8.6,0,-.1,0),'counter':(3.0,4.0,1.57,-.5,0),'counter2':(3.0,5.8,1.57,-.5,0),'behind':(1.0,5.6,.9,-.3,0),'back':(4.2,2.2,0,-.3,0),
 'aisle':(3.0,3.6,-1.57,-.4,0),'aisle2':(5.2,3.6,-1.57,-.4,0),'chiller':(8.2,2.6,-1.57,-.4,0),'machines':(7.6,5.5,-1.57,-.15,0),'seat':(7.6,5.6,3.4,-.15,0),'wide':(8.0,6.3,.72,-.2,0),'ice':(7.9,3.4,0,-.5,0)}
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
