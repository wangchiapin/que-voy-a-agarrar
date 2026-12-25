# 組出 index.html：python3 tools/build.py [game-kit 資料夾]
import sys, os, re
root = os.path.join(os.path.dirname(__file__), '..')
kit = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, '..', '..', 'game-kit')
read = lambda p: open(p, encoding='utf-8').read()
html = read(os.path.join(root, 'tools/template.html'))
plays = read(kit + '/parts/plays.js').replace('REPLACE_GAME_ID', 'mi_restaurante')
for key, val in (('__SETTINGS__', read(kit + '/parts/settings.js')), ('__WORDS__', read(os.path.join(root, 'tools/words.json'))),
                 ('__VOICEHINT__', read(kit + '/parts/voicehint.js')), ('__PLAYS__', plays)):
    html = html.replace(key, val)
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(html)
