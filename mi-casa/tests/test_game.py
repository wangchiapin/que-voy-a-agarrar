# 我的家：python3 tests/test_game.py（需要 playwright；npm i three@0.160.0 供離線使用）
import os, sys, json
from common import *
import common
THREE=open(os.path.join(os.path.dirname(__file__),'..','node_modules/three/build/three.min.js')).read()
_r=common.route
def route2(r):
    if 'three.min.js' in r.request.url: return r.fulfill(status=200,content_type='application/javascript',body=THREE)
    return _r(r)
common.route=route2
R=Runner()

# 從大門口出發，用遊戲自己的走路函式把走得到的格子全部走一遍
BFS='''()=>{const c=__casa,P=c.P,seen=new Map(),q=[{x:P.x,z:P.z,floor:0,h:0}];
 const key=s=>Math.round(s.x/.2)+','+Math.round(s.z/.2)+','+s.floor;seen.set(key(q[0]),q[0]);
 while(q.length){const s=q.shift();for(const[dx,dz]of[[.2,0],[-.2,0],[0,.2],[0,-.2]]){Object.assign(P,s);c.move(dx,dz);
   const n={x:P.x,z:P.z,floor:P.floor,h:P.h},k=key(n);if(!seen.has(k)){seen.set(k,n);q.push(n);}}}
 const found={},missing=[];
 for(const t of c.things){const cx=(t.box.min.x+t.box.max.x)/2,cz=(t.box.min.z+t.box.max.z)/2,cy=(t.box.min.y+t.box.max.y)/2;let ok=false;
  const bx=t.box,mix=(a,b,k)=>a+(b-a)*k,aims=[[.5,.5],[.9,.5],[.1,.5],[.5,.9],[.5,.1],[.9,.9],[.1,.1]].map(([i,j])=>[mix(bx.min.x,bx.max.x,i),mix(bx.min.z,bx.max.z,j)]);
  for(const s of seen.values()){if(s.floor!==t.f||Math.hypot(cx-s.x,cz-s.z)>2.4)continue;
   for(const[ax,az]of aims){Object.assign(P,s);P.yaw=Math.atan2(-(ax-s.x),-(az-s.z));P.pitch=Math.max(-1.1,Math.min(.9,Math.atan2(cy-(s.h+1.6),Math.hypot(ax-s.x,az-s.z))));
    if(c.findThing()===t){ok=true;break;}}
   if(ok)break;}
  if(!ok)missing.push(t.f+':'+t.key);else found[t.key]=1;}
 const out=[...seen.values()].filter(s=>s.x<0||s.x>14||s.z<0||s.z>10).length;
 const up=[...seen.values()].filter(s=>s.floor===1).length;
 return {missing,n:seen.size,up,out,keys:Object.keys(found).length};}'''

with sync_playwright() as p:
    b,pg,errs=common.open_page(p)
    R.check(pg.is_visible('#panel') and pg.evaluate('__casa.paused'),'開始畫面先出現')
    s=pg.evaluate(BFS)
    R.check(s['up']>500,f"走樓梯上得去二樓（二樓可走格子 {s['up']}）")
    R.check(s['out']==0,'走不出房子外面')
    R.check(not s['missing'],f"每件家具都走得到、認得出來（{s['keys']} 種）{s['missing']}")
    walk=lambda x,z,f,dz: pg.evaluate('([x,z,f,dz])=>{const c=__casa;Object.assign(c.P,{x,z,floor:f,h:f*3});c.move(0,dz);return {...c.P}}',[x,z,f,dz])
    a=walk(7.8,.7,0,2.5); R.check(a['floor']==0 and a['z']<1.5,'一樓不能從樓梯背面走進去')
    a=walk(7.8,7,1,-2.5); R.check(a['floor']==1 and a['z']>6,'二樓欄杆擋得住，不會穿過去掉下樓梯')
    a=walk(7.8,7,0,-6); R.check(a['floor']==1 and a['z']<1.5,'從樓梯口直直往上走會到二樓')
    a=walk(7.8,.8,1,6); R.check(a['floor']==0 and a['z']>6,'從二樓樓梯頂往下走會回一樓')
    W=pg.evaluate('__casa.WORDS')
    R.check(all(w[k] for w in W.values() for k in('t','s','py','zy','es','en')),'每個詞的繁簡、拼音、注音、西英文都有')
    R.check(not errs,f'沒有錯誤 {errs}'); b.close()

    b,pg,errs=common.open_page(p)
    pg.click('#go'); R.check(not pg.evaluate('__casa.paused'),'按開始進入遊戲')
    z0=pg.evaluate('__casa.P.z'); pg.evaluate('__casa.P.yaw=0')
    pg.keyboard.down('w'); pg.wait_for_timeout(1200); pg.keyboard.up('w')
    R.check(pg.evaluate('__casa.P.z')<z0-.3,'按 W 會往前走')
    def look_sofa():
        pg.evaluate("Object.assign(__casa.P,{x:3.2,z:7.3,yaw:Math.PI,pitch:-.5,floor:0,h:0})"); pg.wait_for_timeout(500)
    look_sofa()
    R.check(pg.inner_text('#zh')=='沙發' and pg.inner_text('#ph')=='shā fā' and pg.inner_text('#tr')=='sofá','靠近沙發出現卡片')
    for rate,val in(('slow',.45),('normal',.65),('fast',.85)):
        pg.click('#gear'); pg.click(f'button[data-k=rate][data-v={rate}]'); pg.click('#go'); look_sofa(); pg.click('#say')
        u=pg.evaluate('__spoken.at(-1)'); R.check(u['text']=='沙發' and abs(u['rate']-val)<1e-6 and u['lang']=='zh-TW',f'念中文・語速 {rate}')
    pg.keyboard.press('e'); R.check(pg.evaluate('__spoken.length')==4,'按 E 也會念')
    for k,v,sel,want in(('script','simp','#zh','沙发'),('lang','en','#tr','sofa'),('phon','zhuyin','#ph','ㄕㄚ ㄈㄚ'),('phon','both','#ph','shā fā\u3000ㄕㄚ ㄈㄚ'),
                        ('phon','off','#ph',None),('phon','pinyin','#ph','shā fā'),('lang','zh','#tr',None),('lang','es','#tr','sofá'),('script','trad','#zh','沙發')):
        pg.click('#gear'); pg.click(f'button[data-k={k}][data-v={v}]'); pg.click('#go'); look_sofa()
        R.check((not pg.is_visible(sel)) if want is None else pg.inner_text(sel)==want,f'設定 {k}={v}')
        if v=='zh': R.check(pg.locator('#where small').count()==0,'純中文：房間名沒有翻譯')
    pg.click('#gear'); pg.click('button[data-k=lang][data-v=en]'); pg.reload(); pg.wait_for_timeout(800)
    R.check(pg.get_attribute('button[data-k=lang][data-v=en]','aria-pressed')=='true','設定重新整理後還在')
    R.check(not errs,f'沒有錯誤 {errs}'); b.close()

    # 手機：左邊搖桿走路、右邊滑動轉頭
    br=p.chromium.launch(args=['--no-sandbox']); ctx=br.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True)
    ctx.add_init_script(FAKE_SPEECH); ctx.route('**/*',route2); pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(HTML); pg.wait_for_timeout(1000); pg.tap('#go')
    cdp=ctx.new_cdp_session(pg)
    T=lambda t,pts: cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
    a=pg.evaluate('({...__casa.P})')
    T('touchStart',[{'x':80,'y':600,'id':1}]); T('touchMove',[{'x':80,'y':540,'id':1}]); pg.wait_for_timeout(1000)
    T('touchStart',[{'x':80,'y':540,'id':1},{'x':300,'y':400,'id':2}]); T('touchMove',[{'x':80,'y':540,'id':1},{'x':250,'y':400,'id':2}]); pg.wait_for_timeout(300)
    T('touchEnd',[])
    c=pg.evaluate('({...__casa.P})')
    R.check(abs(c['x']-a['x'])+abs(c['z']-a['z'])>.5,'搖桿會走路')
    R.check(abs(c['yaw']-a['yaw'])>.2,'右邊滑動會轉頭（兩指同時）')
    R.check(pg.evaluate("document.documentElement.scrollHeight<=innerHeight"),'整頁不會捲動')
    pg.screenshot(path='/tmp/shots/mobile.png'); R.check(not errs,f'沒有錯誤 {errs}'); br.close()
print('失敗',R.fails); sys.exit(1 if R.fails else 0)
