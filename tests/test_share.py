# 我要放哪裡？：分享成績鈕＋ ?ref=share 記號測試（假 Firebase 記錄 visits／plays 寫入）
# 用法：python3 tests/test_share.py
import sys
from playwright.sync_api import sync_playwright
import common
from common import *

R = Runner()
URL = 'https://wangchiapin.github.io/que-voy-a-agarrar/?ref=share'

def stubs(share='ok', clip='ok'):
    s = "window.confirm=()=>true;window.__shared=[];window.__copied=[];"
    if share == 'none': s += "try{Object.defineProperty(navigator,'share',{value:undefined,configurable:true});}catch(e){}"
    else:
        body = "window.__shared.push(d);"
        if share == 'abort': body += "const e=new Error('x');e.name='AbortError';throw e;"
        if share == 'hang': body += "await new Promise(r=>setTimeout(r,600));"
        s += "navigator.share=async d=>{%s};" % body
    s += "document.execCommand=()=>%s;" % ('false' if clip == 'fail' else 'true')
    s += "try{Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{%s}},configurable:true});}catch(e){}" % ("throw new Error('no')" if clip == 'fail' else "window.__copied.push(t)")
    return s

def page(p, query='?unlock=1&seed=5&fast=1', share='ok', clip='ok', wait=1500):
    b = p.chromium.launch(args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 390, 'height': 800})
    ctx.add_init_script(stubs(share, clip))
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
    ctx.route('**/*', common.route)
    pg.goto(HTML + query); pg.wait_for_timeout(wait)
    return b, pg, errs

def to_end(pg, lang='es', script='trad', score=250, name='', level=1, done=True):
    pg.evaluate("([l,s,n])=>{__hf.S.lang=l;__hf.S.script=s;NAME=n;}", [lang, script, name])
    pg.evaluate("lv=>__hf.startLevel(lv)", level)
    pg.evaluate("([sc,d])=>{__hf.G.score=sc;endGame(d)}", [score, done]); pg.wait_for_timeout(700)

def txt(pg, sel): return ' '.join(pg.inner_text(sel).split())
def vis(pg): return pg.evaluate("!!document.getElementById('shareBtn')")
def ops(pg): return pg.evaluate("window.__ops||[]")
def sh(pg): return pg.evaluate("window.__shared")

with sync_playwright() as p:
    print('結算畫面的分享鈕')
    b, pg, errs = page(p)
    to_end(pg, name='Ana', level=2)
    order = pg.evaluate("[...document.querySelectorAll('#app [data-a=lv],#app [data-a=share],#app [data-a=levels]')].map(b=>b.dataset.a)")
    R.check(order[-3:] == ['lv', 'share', 'levels'], '分享鈕在「再玩一次」之後、「關卡選單」之前 %s' % order)
    R.check(vis(pg), '有分數：顯示分享鈕')
    R.check('Compartir resultado' in txt(pg, '#shareBtn'), '西文介面文字：%s' % txt(pg, '#shareBtn'))
    st = pg.evaluate("(()=>{const c=getComputedStyle(document.getElementById('shareBtn'));return [c.backgroundColor,parseFloat(c.borderTopWidth)]})()")
    R.check(st[0] in ('rgba(0, 0, 0, 0)', 'transparent') and st[1] >= 1, '空心外框樣式 %s' % st)
    stars = pg.evaluate("__hf.G.res.stars")
    pg.click('#shareBtn'); pg.wait_for_timeout(200)
    s = sh(pg)
    R.check(len(s) == 1, '呼叫系統分享選單一次')
    R.check(s and s[0]['url'] == URL, '連結＝公開頁＋?ref=share：%s' % (s and s[0]['url']))
    R.check(s and 'Ana' in s[0]['text'] and '250' in s[0]['text'] and 'nivel 2' in s[0]['text'] and '¿Dónde lo pongo?' in s[0]['text'] and ('%d estrellas' % stars) in s[0]['text'], '西文句子含暱稱、分數、星數、關卡、遊戲名：%s' % (s and s[0]['text']))
    pg.wait_for_timeout(900)
    R.check(vis(pg), '排行榜載入後分享鈕還在')
    R.check(not errs, '沒有網頁錯誤 %s' % errs)
    b.close()

    print('沒暱稱／語言／字體')
    b, pg, errs = page(p)
    to_end(pg, lang='es', name='')
    pg.click('#shareBtn'); pg.wait_for_timeout(200)
    s = sh(pg)
    R.check(s and s[0]['text'].startswith('¡Conseguí 250 puntos') and s[0]['text'].count('!') == 1 + 0 or (s and s[0]['text'].startswith('¡Conseguí 250 puntos')), '西文沒暱稱：%s' % (s and s[0]['text']))
    b.close()
    b, pg, errs = page(p)
    to_end(pg, lang='en', name='Bo', level=3)
    R.check('Share result' in txt(pg, '#shareBtn'), '英文介面：Share result')
    pg.click('#shareBtn'); pg.wait_for_timeout(200)
    s = sh(pg)
    R.check(s and s[0]['text'].startswith('Bo scored 250 points') and 'level 3' in s[0]['text'], '英文句子：%s' % (s and s[0]['text']))
    b.close()
    b, pg, errs = page(p)
    to_end(pg, lang='zh', name='')
    R.check(txt(pg, '#shareBtn') == '分享成績', '繁體純中文：分享成績：%s' % txt(pg, '#shareBtn'))
    pg.click('#shareBtn'); pg.wait_for_timeout(200)
    s = sh(pg)
    R.check(s and s[0]['text'].startswith('我在「我要放哪裡？」第 1 關拿了 250 分') and s[0]['title'].startswith('我要放哪裡？'), '繁體句子，沒暱稱用「我」：%s' % (s and s[0]['text']))
    b.close()
    b, pg, errs = page(p)
    to_end(pg, lang='zh', script='simp', name='小明')
    R.check(txt(pg, '#shareBtn') == '分享成绩', '简体：分享成绩：%s' % txt(pg, '#shareBtn'))
    pg.click('#shareBtn'); pg.wait_for_timeout(200)
    s = sh(pg)
    R.check(s and s[0]['text'].startswith('小明在「我要放哪里？」第 1 关拿了 250 分') and '颗星' in s[0]['text'] and '裡' not in s[0]['text'], '简体句子：%s' % (s and s[0]['text']))
    b.close()
    b, pg, errs = page(p)
    to_end(pg, lang='es', script='simp', name='')
    pg.click('#shareBtn'); pg.wait_for_timeout(200)
    s = sh(pg)
    R.check(s and s[0]['title'].startswith('我要放哪里？'), '西文＋简体：標題的中文名用简体：%s' % (s and s[0]['title']))
    b.close()

    print('分享選單的各種結果')
    b, pg, errs = page(p, share='abort')
    to_end(pg); before = pg.inner_text('#shareBtn')
    pg.click('#shareBtn'); pg.wait_for_timeout(200)
    R.check(pg.inner_text('#shareBtn') == before and pg.evaluate("window.__copied") == [], '玩家關掉選單：文字不變、不複製')
    b.close()
    b, pg, errs = page(p, share='none')
    to_end(pg); pg.click('#shareBtn'); pg.wait_for_timeout(250)
    cp = pg.evaluate("window.__copied")
    R.check(len(cp) == 1 and cp[0].endswith('\n' + URL), '不支援分享選單：複製「句子＋連結」')
    R.check('Copiado' in pg.inner_text('#shareBtn'), '按鈕顯示已複製')
    pg.wait_for_timeout(2500)
    R.check('Compartir resultado' in pg.inner_text('#shareBtn'), '約 2 秒後文字恢復')
    b.close()
    b, pg, errs = page(p, share='none', clip='fail')
    to_end(pg); pg.click('#shareBtn'); pg.wait_for_timeout(250)
    R.check('No se pudo' in pg.inner_text('#shareBtn'), '連複製也失敗：顯示複製失敗')
    b.close()
    b, pg, errs = page(p, share='hang')
    to_end(pg)
    pg.evaluate("document.getElementById('shareBtn').click();document.getElementById('shareBtn').click()"); pg.wait_for_timeout(900)
    R.check(len(sh(pg)) == 1, '連點兩下只分享一次')
    b.close()

    print('不該出現／該出現的情況')
    b, pg, errs = page(p)
    to_end(pg, score=0)
    R.check(not vis(pg), '0 分沒有分享鈕')
    b.close()
    b, pg, errs = page(p)
    to_end(pg, score=120, done=False)
    R.check(vis(pg), '愛心用完但有分數：也能分享')
    b.close()

    print('?ref=share 記號')
    def refcase(query, label, expect):
        b, pg, errs = page(p, query='?unlock=1&seed=5&fast=1' + query, wait=3200)
        pg.evaluate("__hf.startLevel(1)"); pg.wait_for_timeout(700)
        o = [x for x in ops(pg) if x['p'].startswith('visits/') or (x['k'] == 'add' and x['p'] == 'plays')]
        R.check(len(o) >= 2 and all((x['d'].get('ref') == expect) if expect else ('ref' not in x['d']) for x in o), '%s %s' % (label, o))
        if expect: R.check(pg.evaluate("sessionStorage.getItem('hg.ref')") == expect, '記號暫存在 sessionStorage')
        b.close()
    refcase('&ref=share', '帶 ?ref=share：visits／plays 都有 ref=share', 'share')
    refcase('&ref=SHARE', '大小寫轉小寫', 'share')
    refcase('', '沒帶：不寫 ref', None)
    refcase('&ref=%3Cscript%3E', '不合規的記號不寫入', None)

print('FAILS', R.fails); sys.exit(1 if R.fails else 0)
