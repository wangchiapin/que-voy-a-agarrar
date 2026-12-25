# 重做分享縮圖 og.jpg：python3 tools/og.py（在遊戲資料夾裡執行）
import os, sys
sys.path.insert(0, 'tests')
__file__ = os.path.abspath('tests/x.py')
exec(open('tests/shots.py').read().split("views={")[0])
with sync_playwright() as p:
    b, pg, errs = common.open_page(p, width=1200, height=630)
    pg.click('#go')
    pg.evaluate('()=>{const c=__casa;Object.assign(c.P,{x:6.4,z:7.6,yaw:.55,pitch:-.2,floor:0,h:0});c.render();}')
    pg.wait_for_timeout(7600)
    pg.evaluate('''()=>{for(const id of ['top','dot','card','help','joy'])document.getElementById(id).style.display='none';
      const d=document.createElement('div');d.style.cssText='position:fixed;left:40px;bottom:36px;padding:16px 34px 18px;background:#fffaf2;border:3px solid #3b2c4d;border-radius:24px;box-shadow:8px 8px 0 rgba(59,44,77,.35);color:#33302b;line-height:1.2';
      d.innerHTML='<div style="font-size:66px;font-weight:700">我的小吃店</div><div style="font-size:34px;color:#c2546a;font-weight:700">Mi restaurante</div>';document.body.appendChild(d);__casa.render();}''')
    pg.wait_for_timeout(300)
    pg.screenshot(path='og.jpg', type='jpeg', quality=88)
    print(errs); b.close()
