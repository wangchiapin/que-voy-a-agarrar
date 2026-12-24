import sys, os
from common import *
THREE=open(os.path.join(os.path.dirname(__file__),'..','node_modules/three/build/three.min.js')).read()
import common
_r=common.route
def route2(r):
    if 'three.min.js' in r.request.url: return r.fulfill(status=200,content_type='application/javascript',body=THREE)
    return _r(r)
common.route=route2
views={'start':None,'door':(9.25,8.25,.72,-.14,0),'back':(5,7.7,0,-.12,0),'front':(5,2.0,3.14,-.15,0),
 'board':(5,2.3,0,.05,0),'desk':(3.8,3.5,0,-.7,0),'tdesk':(8.6,1.6,-.2,-.6,0),'west':(5.5,5,1.57,0,0),'east':(5,4.5,-1.57,.02,0),'hall':(11.2,8.4,0,-.1,0),'ceil':(5,8,.1,.45,0)}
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
