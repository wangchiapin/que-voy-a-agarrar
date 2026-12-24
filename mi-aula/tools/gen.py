import subprocess,json,re,unicodedata
from pypinyin import pinyin
words=json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(require('./tools/words.js')))"]))
gt=json.loads(subprocess.check_output(['node','-e',"const {reading}=require('/home/claude/game-kit/bank/gt_compare.js');console.log(JSON.stringify(Object.fromEntries(require('./tools/words.js').map(w=>[w.id,[...w.t].map((_,i)=>reading(w.t+'。',i).py)]))))"]))
TONE={'\u0304':'','\u0301':'ˊ','\u030c':'ˇ','\u0300':'ˋ'}
INI=dict(zip('b p m f d t n l g k h j q x zh ch sh r z c s'.split(),'ㄅㄆㄇㄈㄉㄊㄋㄌㄍㄎㄏㄐㄑㄒㄓㄔㄕㄖㄗㄘㄙ'))
FIN={'a':'ㄚ','o':'ㄛ','e':'ㄜ','ai':'ㄞ','ei':'ㄟ','ao':'ㄠ','ou':'ㄡ','an':'ㄢ','en':'ㄣ','ang':'ㄤ','eng':'ㄥ','er':'ㄦ','i':'ㄧ','ia':'ㄧㄚ','ie':'ㄧㄝ','iao':'ㄧㄠ','iu':'ㄧㄡ','ian':'ㄧㄢ','in':'ㄧㄣ','iang':'ㄧㄤ','ing':'ㄧㄥ','iong':'ㄩㄥ','u':'ㄨ','ua':'ㄨㄚ','uo':'ㄨㄛ','uai':'ㄨㄞ','ui':'ㄨㄟ','uan':'ㄨㄢ','un':'ㄨㄣ','uang':'ㄨㄤ','ong':'ㄨㄥ','ü':'ㄩ','üe':'ㄩㄝ','üan':'ㄩㄢ','ün':'ㄩㄣ'}
def zhuyin(p):
    d=unicodedata.normalize('NFD',p); tone=None
    for m,z in TONE.items():
        if m in d: tone=z; d=d.replace(m,'')
    s=unicodedata.normalize('NFC',d)
    if s.startswith('yu'): ini,f='', 'ü'+s[2:]
    elif s.startswith('y'): ini,f='', s[1:] if s[1:].startswith('i') else 'i'+s[1:]; f={'iou':'iu'}.get(f,f)
    elif s.startswith('w'): ini,f='', s[1:] if s[1:].startswith('u') else 'u'+s[1:]; f={'uei':'ui','uen':'un','ueng':'ueng'}.get(f,f)
    else:
        ini=next((i for i in sorted(INI,key=len,reverse=True) if s.startswith(i)),''); f=s[len(ini):]
        if ini in('j','q','x') and f.startswith('u'): f='ü'+f[1:]
        if ini in('zh','ch','sh','r','z','c','s') and f=='i': f=''
    z=INI.get(ini,'')+(FIN[f] if f else '')
    return '˙'+z if tone is None else z+tone
out={}
for w in words:
    base=[x[0] for x in pinyin(w['t'])]
    py=[g or b for g,b in zip(gt[w['id']],base)]
    w['py']=' '.join(py); w['zy']=' '.join(zhuyin(p) for p in py); out[w['id']]={k:w[k] for k in ('t','s','py','zy','es','en')}
    print(w['t'],w['py'],w['zy'],end='；')
json.dump(out,open('tools/words.json','w'),ensure_ascii=False,separators=(',',':'))
