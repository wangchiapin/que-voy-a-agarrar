# 從教室版的樣板改出小吃店版（只在建立時跑一次）
src=open('../mi-aula/tools/template.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global src
    assert a in src,a
    src=src.replace(a,b,n)
def cut(a,b,new):
    global src
    i=src.index(a);j=src.index(b);src=src[:i]+new+src[j:]
src=src.replace('我的教室 · Mi aula','我的小吃店 · Mi restaurante')
src=src.replace('https://wangchiapin.github.io/mi-aula/','https://wangchiapin.github.io/que-voy-a-agarrar/mi-restaurante/')
rep('在教室裡走一走，學東西的中文 · Recorre el aula y aprende las cosas en chino','在台灣小吃店走一走，學食物和東西的中文 · Recorre un restaurante taiwanés y aprende en chino')
rep('第一人稱 3D 台灣學校教室，走近東西會顯示中文、拼音或注音和翻譯。給西班牙語和英語使用者學中文教室詞彙。','第一人稱 3D 台灣小吃店，走近食物和東西會顯示中文、拼音或注音和翻譯。給西班牙語和英語使用者。')
i=src.index('const UI={');j=src.index('  go:[',i)
src=src[:i]+"""const UI={
  title:['我的小吃店','我的小吃店','Mi restaurante','My snack shop'],
  intro:['在小吃店裡走一走，走近食物和東西就知道它的中文。','在小吃店里走一走，走近食物和东西就知道它的中文。','Camina por el restaurante y acércate a la comida y las cosas para ver su nombre en chino.','Walk around the shop and get close to food and things to see their Chinese names.'],
"""+src[j:]
models=r'''
  /* ---------- 小吃店 ---------- */
  signboard(){box(3.4,.62,.08,0x8b3a2e,0,2.6,0);const m=new THREE.Mesh(plane,SIGN);m.scale.set(3.25,.5,1);m.position.set(0,2.6,.047);m.userData.keep=true;parent.add(m);},
  menu(){box(1.76,1.2,.04,0x8b6744,0,1.85,0);const m=new THREE.Mesh(plane,MENU);m.scale.set(1.66,1.1,1);m.position.set(0,1.85,.027);m.userData.keep=true;parent.add(m);},
  ordersheet(){box(.15,.006,.22,0xfffdf7,0,.004,0);for(let i=0;i<7;i++){box(.09,.002,.006,GREY,-.012,.009,-.075+i*.025);box(.014,.002,.014,0xd9483b,.05,.009,-.075+i*.025);}},
  register(){box(.38,.1,.34,0x55585c,0,.05,0);box(.34,.09,.16,0x3f3b37,0,.13,-.08);const s=box(.26,.14,.03,0x7fa8c9,0,.27,-.1);s.rotation.x=-.25;for(let i=0;i<4;i++)for(let j=0;j<3;j++)box(.035,.014,.03,WHITE,-.075+i*.05,.108,.04+j*.042);},
  coins(){for(const[x,z,h,c]of[[0,0,4,0xd8b24a],[.055,.02,2,0xd5dadd],[-.03,.055,3,0xc08a55]])for(let i=0;i<h;i++)cyl(.022,.022,.008,c,x,.005+i*.009,z,14);},
  money(){[[0xe39a8c,0],[0x9fc4a0,.35],[0x8fb0d8,-.3]].forEach(([c,a],i)=>{const g=box(.17,.003,.08,c,i*.012,.003+i*.004,0);g.rotation.y=a;});},
  receipt(){box(.06,.003,.15,0xfffdf7,0,.003,0);for(let i=0;i<5;i++)box(.04,.002,.004,GREY,0,.006,-.045+i*.022);},
  bag(){const c=0xf2a6a0;box(.2,.17,.13,c,0,.085,0);for(const i of[-.055,.055]){const t=new THREE.Mesh(new THREE.TorusGeometry(.035,.007,6,16,3.1416),mat(c));t.position.set(i,.17,0);parent.add(t);}},
  togo(){box(.2,.06,.14,0xe9d3ae,0,.03,0);box(.21,.012,.15,0xd8b98a,0,.066,0);box(.02,.014,.155,0xd9483b,.03,.068,0);},
  straw(){cyl(.05,.042,.1,0x8fb8cf,0,.05,0);for(let i=0;i<6;i++){const s=cyl(.006,.006,.2,[0xd9483b,0x4f7fb0,0xf2b134][i%3],Math.cos(i)*.022,.14,Math.sin(i)*.022,6);s.rotation.z=Math.cos(i)*.16;}},
  stable(){box(.86,.05,.86,0xc09a6e,0,.74,0);box(.9,.025,.9,0x8b6744,0,.71,0);for(const i of[-1,1])for(const j of[-1,1])box(.05,.7,.05,GREY,i*.37,.35,j*.37);},
  stool(){cyl(.17,.17,.05,0xd9483b,0,.45,0);for(let i=0;i<4;i++){const a=i*1.5708+.785;cyl(.016,.016,.43,GREY,Math.cos(a)*.11,.215,Math.sin(a)*.11,8);}},
  holder(){cyl(.045,.04,.12,0x6fbf8f,0,.06,0);for(let i=0;i<9;i++){const s=box(.008,.2,.008,0xc09a6e,Math.cos(i*2.4)*.025,.15,Math.sin(i*2.4)*.025);s.rotation.z=Math.cos(i*2.4)*.14;}},
  soysauce(){cyl(.033,.036,.11,0x4a2f22,0,.055,0);cyl(.014,.028,.035,0x4a2f22,0,.125,0);cyl(.018,.018,.025,0xd9483b,0,.153,0);box(.05,.045,.004,0xfff1d6,0,.06,.035);},
  chili(){cyl(.042,.042,.08,0xc9372c,0,.04,0);cyl(.044,.044,.025,0xf2b134,0,.093,0);box(.05,.035,.004,0xfff1d6,0,.042,.043);},
  vinegar(){cyl(.026,.03,.13,0x8a5a2b,0,.065,0);cyl(.01,.022,.035,0x8a5a2b,0,.147,0);cyl(.014,.014,.02,WHITE,0,.173,0);box(.04,.05,.004,0xfffdf7,0,.07,.03);},
  toothpick(){cyl(.028,.028,.07,WHITE,0,.035,0);for(let i=0;i<10;i++)box(.004,.04,.004,0xd8b98a,Math.cos(i*2.4)*.016,.085,Math.sin(i*2.4)*.016);},
  drinkfridge(){box(.9,1.9,.6,0xe8e8e4,0,.95,0);box(.78,1.5,.02,0xbfe0e8,0,1.02,.31);for(let k=0;k<4;k++){box(.76,.025,.03,GREY,0,.36+k*.36,.32);for(let i=0;i<6;i++)cyl(.04,.04,.2,[0xd9483b,0x6f9467,0xf2b134,0x4f7fb0,0x8a5a2b,0xf4f2ec][(i+k*2)%6],-.3+i*.12,.48+k*.36,.33,10);}box(.035,.5,.035,DARK,.36,1.1,.36);box(.8,.16,.015,0x4f7fb0,0,1.83,.31);},
  souppot(){cyl(.2,.19,.28,0xd5dadd,0,.14,0);cyl(.205,.205,.02,GREY,0,.285,0);cyl(.18,.18,.012,0xd9a85c,0,.29,0);for(const i of[-.23,.23])box(.08,.025,.05,DARK,i,.22,0);},
  wok(){cyl(.24,.1,.11,DARK,0,.055,0);cyl(.22,.22,.008,0x55585c,0,.108,0);box(.22,.03,.04,0x7b5a3c,.33,.09,0);for(const[x,z,c]of[[-.06,.03,0x6fae5f],[.05,-.05,0xc9493d],[.02,.07,0xf0c23c]])ball(.035,c,x,.12,z).scale.y=.5;},
  steamer(){for(let k=0;k<3;k++){cyl(.19,.19,.09,0xd8b98a,0,.047+k*.1,0);cyl(.195,.195,.018,0x9b7650,0,.09+k*.1,0);}cyl(.08,.2,.07,0xc09a6e,0,.34,0);ball(.025,0x8b6744,0,.385,0);},
  gas(){cyl(.17,.17,.56,0xb9bcbd,0,.3,0);const b=ball(.17,0xb9bcbd,0,.58,0);b.scale.y=.45;cyl(.04,.04,.08,DARK,0,.68,0);const t=new THREE.Mesh(new THREE.TorusGeometry(.1,.012,6,20),mat(GREY));t.rotation.x=1.5708;t.position.y=.72;parent.add(t);},
  apron(){box(.4,.56,.035,0x47698c,0,1.05,0);box(.22,.2,.035,0x47698c,0,1.42,0);box(.22,.14,.008,0x5d82a6,0,.98,.022);for(const i of[-.08,.08])box(.012,.14,.012,DARK,i,1.58,0);},
  braised(){cyl(.085,.055,.07,WHITE,0,.035,0);const r=ball(.075,0xfffdf7,0,.064,0);r.scale.y=.4;for(let i=0;i<9;i++)box(.024,.018,.024,i%3?0x7a3f22:0xa85a2a,Math.cos(i*2.4)*.04*(i%3?1:.5),.098,Math.sin(i*2.4)*.04).rotation.y=i;box(.03,.01,.045,0xf2d84a,.052,.09,.02);},
  noodle(){cyl(.14,.085,.1,0xd9483b,0,.05,0);cyl(.125,.125,.006,0xb5622c,0,.102,0);for(let i=0;i<5;i++){const t=new THREE.Mesh(new THREE.TorusGeometry(.03+i*.009,.006,6,18,4),mat(0xf6e2a0));t.rotation.set(1.5708,0,i*1.7);t.position.set(-.02,.108,.01);parent.add(t);}for(const[x,z]of[[.05,-.04],[.07,.03],[.02,.06]])box(.05,.028,.038,0x7a3f22,x,.118,z).rotation.y=x*20;for(const[x,z]of[[-.06,-.05],[-.04,-.07]])ball(.03,0x4f8f57,x,.112,z).scale.y=.45;},
  dumpling(){cyl(.13,.1,.02,0xbfe0e8,0,.012,0);for(let i=0;i<8;i++){const a=i*.785,r=i<6?.075:.025;const d=ball(.033,0xfff1d6,Math.cos(a*(i<6?1.33:1))*r,.04,Math.sin(a*(i<6?1.33:1))*r);d.scale.set(1.3,.7,.8);d.rotation.y=-a;}},
  egg(){cyl(.09,.065,.025,WHITE,0,.014,0);for(const[x,z]of[[-.035,.01],[.035,-.015]]){const e=ball(.036,0x9b5a2a,x,.052,z);e.scale.set(1.25,.95,.95);}},
  greens(){cyl(.115,.085,.025,WHITE,0,.014,0);for(let i=0;i<22;i++){const g=ball(.03,i%3?0x4f8f57:0x76b25c,Math.cos(i*2.4)*.06*((i%5)/5+.2),.035+(i%4)*.009,Math.sin(i*2.4)*.06*((i%5)/5+.2));g.scale.set(1.4,.45,.7);g.rotation.y=i;}for(let i=0;i<5;i++)ball(.008,0x8a5a2b,Math.cos(i*1.3)*.025,.075,Math.sin(i*1.3)*.025);},
  meatball(){cyl(.085,.055,.075,0x8fb8cf,0,.038,0);cyl(.076,.076,.006,0xf2e3b0,0,.077,0);for(const[x,z]of[[-.028,.01],[.03,.018],[.004,-.033]]){ball(.025,0xe8cfc0,x,.082,z);}for(let i=0;i<5;i++)box(.012,.006,.012,0x4f8f57,Math.cos(i*2)*.045,.084,Math.sin(i*2)*.045);},
  tofu(){box(.17,.018,.13,WHITE,0,.01,0);for(const[x,z]of[[-.04,-.025],[.04,-.025],[-.04,.03],[.04,.03]]){box(.065,.04,.045,0xfffbe8,x,.04,z);box(.02,.008,.018,0x4a2f22,x,.064,z);}},
  boba(){cyl(.052,.04,.16,0xd8a878,0,.08,0);cyl(.056,.056,.014,WHITE,0,.167,0);const s=cyl(.008,.008,.15,0xd9483b,.014,.23,0,8);s.rotation.z=-.2;for(let i=0;i<12;i++)ball(.009,0x2e1f18,Math.cos(i*2.4)*.035,.014+(i%3)*.012,Math.sin(i*2.4)*.035+.012);box(.06,.05,.004,0xfff1d6,0,.09,.05);},
  scooter(){const C=0x5fa8d3;for(const z of[-.55,.55]){const w=cyl(.2,.2,.11,DARK,0,.2,z,22);w.rotation.z=1.5708;const h=cyl(.09,.09,.115,GREY,0,.2,z,14);h.rotation.z=1.5708;}box(.3,.08,.6,C,0,.3,.02);box(.34,.34,.55,C,0,.52,-.38);box(.28,.09,.6,DARK,0,.74,-.33);const f=box(.32,.68,.1,C,0,.62,.45);f.rotation.x=-.22;box(.06,.3,.06,GREY,0,1.0,.38);box(.56,.045,.045,DARK,0,1.14,.37);box(.16,.13,.1,C,0,1.07,.4);ball(.045,0xfff6c8,0,1.07,.46);for(const i of[-.25,.25]){box(.012,.14,.012,GREY,i,1.22,.37);box(.09,.055,.012,0xbfe0e8,i,1.3,.37);}},
'''
rep('  mop(){cyl(.018',models.rstrip()+'\n  mop(){cyl(.018')
rep('const M={',r'''const textTex=(w,h,draw)=>new THREE.MeshBasicMaterial({map:canvasTex(w,h,draw)});
const FONT='"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
const SIGN=textTex(1040,160,(g,w,h)=>{g.fillStyle='#b8402f';g.fillRect(0,0,w,h);g.strokeStyle='#ffe9b0';g.lineWidth=8;g.strokeRect(10,10,w-20,h-20);
  g.fillStyle='#fff6dc';g.font='bold 96px '+FONT;g.textAlign='center';g.textBaseline='middle';g.fillText('阿 明 小 吃 店',w/2,h/2+4);});
const MENU=textTex(830,550,(g,w,h)=>{g.fillStyle='#fff4d8';g.fillRect(0,0,w,h);g.fillStyle='#b8402f';g.fillRect(0,0,w,92);g.fillStyle='#fff6dc';g.font='bold 58px '+FONT;g.textAlign='center';g.textBaseline='middle';g.fillText('菜 單',w/2,49);
  g.font='bold 40px '+FONT;[['滷肉飯',35],['牛肉麵',150],['水餃（10個）',70],['滷蛋',15],['燙青菜',40],['貢丸湯',35],['豆腐',30],['珍珠奶茶',55]].forEach(([n,p],i)=>{const x=i<4?36:w/2+22,y=150+(i%4)*105;
    g.fillStyle='#3b2c2c';g.textAlign='left';g.fillText(n,x,y);g.fillStyle='#b8402f';g.textAlign='right';g.fillText(p+'元',x+355,y);g.fillStyle='#e8c98a';g.fillRect(x,y+40,355,3);});});
const M={''')
rep('const NOSHADOW=[',"const NOSHADOW=['signboard','menu','apron',")
cut('/* ---------- 教室（x 0~10）','/* 戶外天空 */',open('tools/scene.js',encoding='utf-8').read())
cut('/* ========== 日系背景美術風','/* 有窗戶的房間',open('tools/decor.js',encoding='utf-8').read())
cut('/* 有窗戶的房間','const SUNDIR=',"/* 有窗戶的房間：cs＝各扇窗的中心 */\nconst SUN=[{f:0,r:[0,9,3,8],side:'w',cs:[4.3,6.6],c:5.5,hw:.98,y0:.75,y1:2.35}];\n")
rep("const CAST={sdesk:'top',tdesk:'top',lectern:1,bookcase:1,locker:1,water:1,recycle:1};","const CAST={table:'top',counter:1,fridge:1,drinkfridge:1};")
rep("const top=t.f*H+(t.key==='sdesk'?.74:.79);","const top=t.f*H+.765;")
rep("if(key==='r_hall')body+","if(key==='r_front')body+")
cut('/* ---------- 玩家 ---------- */','/* 走一段位移','''/* ---------- 玩家 ---------- */
const P={x:5.6,z:9.3,yaw:0.42,pitch:-0.08,floor:0,h:0};
function blocked(x,z){
  return solids[0].some(s=>{const dx=x-Math.max(s.x0,Math.min(x,s.x1)),dz=z-Math.max(s.z0,Math.min(z,s.z1));return dx*dx+dz*dz<R*R;});
}
function step(dx,dz){
  if(dx&&!blocked(P.x+dx,P.z))P.x+=dx;
  if(dz&&!blocked(P.x,P.z+dz))P.z+=dz;
}
''')
src=src.replace("v:t.key==='platform'?99:","v:").replace("||t.key==='platform')continue;",")continue;")
rep('window.__casa=window.__aula=','window.__casa=window.__tienda=')
open('tools/template.html','w',encoding='utf-8').write(src)
