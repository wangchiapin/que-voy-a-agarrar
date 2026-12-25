/* ---------- 便利商店：x 0~10，店內 z0~8，騎樓 z8~10（大馬路那邊） ---------- */
const ROOMS=[[['r_cashier',0,2.4,0,8,0xc4c0b6,0xf4efe2],['r_shop',2.4,10,0,5,0xd4d0c6,0xf4f1e6],['r_shop',2.4,6.6,5,8,0xd4d0c6,0xf4f1e6],['r_seat',6.6,10,5,8,0xc4b49c,0xfbf0d6],['r_front',0,10,8,10,0xaaa79f,0xdfe7e4]],[]];
const ceil=new THREE.MeshBasicMaterial({color:0xdedbd2});
const FLOOR={r_cashier:'tiles',r_shop:'tiles',r_seat:'planks',r_front:'stone'};
function floorSkin(key,fc,w,d,x,y,z){
  const t=TEX[FLOOR[key]||'planks'].clone();t.repeat.set(w/1.6,d/1.6);t.offset.set((x-w/2)/1.6%1,-(z+d/2)/1.6%1);t.needsUpdate=true;
  decal(toon(fc,t),w,d,x,y,z);
}
for(const [key,x0,x1,z0,z1,fc] of ROOMS[0]){box(x1-x0,.1,z1-z0,fc,(x0+x1)/2,-.05,(z0+z1)/2);floorSkin(key,fc,x1-x0,z1-z0,(x0+x1)/2,.002,(z0+z1)/2);}
box(60,.1,60,0x8d9096,5,-.2,5);
box(10,.1,10,0,5,H+.05,5).material=ceil;
const roomColor=(f,x,z)=>{const r=ROOMS[f].find(r=>x>r[1]&&x<r[2]&&z>r[3]&&z<r[4]);return r?r[6]:0xdcd3c3;};
const WAIN={r_cashier:[0xf2b866,0xd9763a],r_shop:[0xf2b866,0xd9763a],r_seat:[0xc98a62,0x8b4a34]};
function wall(f,axis,at,from,to,doors,hh){
  const top=H;hh=hh||top;let a=from;const parts=[];
  for(const [c,w] of (doors||[])){parts.push([a,c-w/2]);a=c+w/2;
    if(hh>2.3){const p=axis==='x'?[c,at]:[at,c];box(axis==='x'?w:.14,top-2.25,axis==='x'?.14:w,0xdcd3c3,p[0],(2.25+top)/2,p[1]);}}
  parts.push([a,to]);
  if(hh>2.3)for(const [c,w] of (doors||[])){
    for(const s of[-1,1]){const v=c+s*w/2;box(axis==='x'?.08:.19,2.25,axis==='x'?.19:.08,0x8b6744,axis==='x'?v:at,1.125,axis==='x'?at:v);}
    box(axis==='x'?w+.08:.19,.08,axis==='x'?.19:w+.08,0x8b6744,axis==='x'?c:at,2.25,axis==='x'?at:c);
  }
  for(const [p,q] of parts){
    if(q-p<.02)continue;
    const cuts=[p,q];for(const r of ROOMS[f])for(const v of(axis==='x'?[r[1],r[2]]:[r[3],r[4]]))if(v>p+.01&&v<q-.01)cuts.push(v);
    cuts.sort((m,n)=>m-n);
    for(let i=0;i<cuts.length-1;i++){
      const s=cuts[i],e=cuts[i+1],mid=(s+e)/2;if(e-s<.01)continue;
      for(const side of[-1,1]){const col=axis==='x'?roomColor(f,mid,at+side*.2):roomColor(f,at+side*.2,mid);
        if(axis==='x')box(e-s,hh,.07,col,mid,hh/2,at+side*.035);else box(.07,hh,e-s,col,at+side*.035,hh/2,mid);
        const px=axis==='x'?mid:at+side*.2,pz=axis==='x'?at+side*.2:mid;
        if(px<0||px>10||pz<0||pz>10)continue;
        const face=axis==='x'?(side>0?0:Math.PI):(side>0?Math.PI/2:-Math.PI/2);
        const at2=(off,y)=>axis==='x'?[mid,y,at+side*off]:[at+side*off,y,mid];
        const rm=ROOMS[f].find(r=>px>r[1]&&px<r[2]&&pz>r[3]&&pz<r[4]),pc=rm&&WAIN[rm[0]];
        if(pc&&hh>2){const L=e-s,put1=(w,h2,t,c,u,y,off)=>axis==='x'?box(w,h2,t,c,u,y,at+side*off):box(t,h2,w,c,at+side*off,y,u);
          put1(L,.8,.02,pc[0],mid,.5,.08);put1(L,.05,.05,pc[1],mid,.92,.09);}
        const sk=at2(.1,.05);box(axis==='x'?e-s:.014,.1,axis==='x'?.014:e-s,0x8b6744,...sk);
        const fl=at2(.22,.012);decal(edge,e-s,.3,fl[0],fl[1],fl[2],face+Math.PI);
        if(hh>2){const up=at2(.072,hh-.2),v=new THREE.Mesh(plane,edgeTop);v.scale.set(e-s,.4,1);v.position.set(...up);v.rotation.y=face;v.userData.keep=true;scene.add(v);}
      }
    }
    if(axis==='x')solid(f,p,q,at-.07,at+.07,true);else solid(f,at-.07,at+.07,p,q,true);
  }
}
wall(0,'x',0,0,10);wall(0,'z',0,0,8);wall(0,'z',10,0,8);
wall(0,'x',8,0,10,[[5,1.8]]);             // 自動門
wall(0,'x',10,0,10,[],1.0);
wall(0,'z',0,8,10,[],1.0);wall(0,'z',10,8,10,[],1.0);

function item(key,x,z,up,rot,model){put(key,0,x,z,rot||0,.1,.1,up+.05,{up,pass:true,small:true,model});}
function deco(model,x,z,up,rot){put(model,0,x,z,rot||0,.1,.1,0,{up,pass:true,silent:true});}
/* 門口 */
put('signboard',0,5,8.14,0,3.4,.1,2.6,{pass:true});
put('autodoor',0,5,7.93,0,1.8,.06,1.1,{pass:true});
/* 櫃台（兩頭可以走進去當店員） */
put('counter',0,1.6,4.7,1,4.2,.64,.6,{arg:4.2});
const CT=.87;
item('teaegg',1.65,3.0,CT);item('oden',1.6,3.65,CT);item('hotdog',1.65,4.3,CT,1);
item('register',1.55,5.1,CT,3);item('coins',1.75,5.48,CT);item('money',1.72,5.72,CT,1);item('receipt',1.75,5.95,CT);
item('donation',1.65,6.25,CT);item('bag',1.55,6.6,CT);
/* 後面的工作台 */
put('counter',0,.4,4.2,1,3.4,.6,.6,{arg:3.4,silent:true});
item('coffee',.38,3.0,CT,1);item('micro',.38,4.0,0,1);item('straw',.4,4.75,CT);
put('cigarette',0,.12,5.5,1,1.6,.16,1.75,{pass:true});
put('apron',0,.12,2.0,1,.4,.08,1.2,{pass:true});
put('parcel',0,.4,7.3,0,.6,.9,.8);
put('camera',0,.3,7.75,1,.2,.2,2.6,{pass:true,up:2.6});
put('poster',0,.11,3.9,1,1.3,.04,2.15,{pass:true});
/* 飲料櫃（後面整排） */
for(const x of[2.2,3.15,4.1,5.05,6.0])put('drinkfridge',0,x,.35,0,.9,.6,1.2,{silent:x!==2.2});
['water','milk','soda','juice','tea','beer'].forEach((k,i)=>{const x=[2.45,3.15,3.85,4.55,5.25,5.95][i],y=i%2?.74:1.1;box(.34,.03,.14,0xd5dadd,x,y-.015,.73);for(const d of[-.1,.1])deco(k,x+d,.71,y);item(k,x,.74,y);});
/* 貨架兩排：貨架本身擋路的範圍比看起來窄，架上的東西才點得到 */
for(const x of[4.1,6.3])put('gondola',0,x,3.6,0,.5,2.3,.9,{silent:x!==4.1});
function shelfRow(key,x,side,z,y){item(key,x+side*.3,z,y,side>0?1:3);for(const d of[-.24,.24])deco(key,x+side*.29,z+d,y,side>0?1:3);}
shelfRow('instant',4.1,-1,2.9,.9);shelfRow('cookie',4.1,-1,3.65,.9);shelfRow('chips',4.1,-1,4.4,.9);
shelfRow('candy',4.1,1,2.9,.9);shelfRow('chocolate',4.1,1,3.65,.9);shelfRow('bread',4.1,1,4.4,.9);
shelfRow('tissue',6.3,-1,2.9,.9);shelfRow('toothbrush',6.3,-1,3.65,.9);shelfRow('toothpaste',6.3,-1,4.4,.9);
shelfRow('battery',6.3,1,2.9,.9);shelfRow('mask',6.3,1,3.65,.9);
for(const x of[4.1,6.3])for(const sd of[-1,1])for(let i=0;i<9;i++)deco(['cookie','chips','instant','candy','tissue'][(i+(sd>0?2:0)+(x>5?1:0))%5],x+sd*.29,2.65+i*.24,.42,sd>0?1:3);
/* 右邊：冷藏櫃 */
put('chiller',0,9.7,2.6,3,3.2,.5,1.5);
[['riceball',1.35,.92],['sandwich',2.1,.92],['bento',2.95,.92],['salad',3.75,.92],['pudding',1.7,.52],['yogurt',2.6,.52]].forEach(([k,z,y])=>{item(k,9.38,z,y,3);for(const d of[-.22,.22])deco(k,9.4,z+d,y,3);});
/* 冰櫃 */
put('freezer',0,7.95,1.9,1,1.4,.75,.6);
item('icecream',7.95,1.9,.87);deco('icecream',7.95,1.6,.87);deco('icecream',7.95,2.2,.87);
put('toilet',0,8.3,.1,0,.9,.1,1.2,{pass:true});
/* 右邊靠前：機器 */
put('atm',0,9.62,4.8,3,.6,.55,1.1);
put('kiosk',0,9.62,5.55,3,.6,.55,1.1);
put('copier',0,9.55,6.4,3,.75,.65,.8);
/* 座位區 */
put('table',0,8.2,7.55,0,2.6,.5,.75,{model:'bartable'});
for(const x of[7.3,8.2,9.1])put('stool',0,x,6.95,0,.34,.34,.45);
for(const [x] of [[2.6],[8.2]])put('window',0,x,7.9,2,2.14,.14,1.55,{pass:true,arg:'big',silent:x<5});
put('basket',0,6.1,6.6,0,.45,.35,.35);
put('clock',0,.11,6.4,1,.5,.1,2.45,{up:.6,pass:true});
put('ac',0,8.2,7.82,2,1.0,.25,2.45,{pass:true});
for(const x of[1.3,3.4,5.2,7.2,9])for(const z of[1.4,4,6.6,9])put('light',0,x,z,0,1.2,.2,2.9,{up:2.9,pass:true,silent:true});
/* 騎樓 */
put('umbrella',0,6.4,8.3,0,.3,.3,.7);
put('trash',0,8.6,8.4,0,.36,.36,.4);
put('recycle',0,9.3,8.4,0,.45,.39,.5);
put('scooter',0,1.4,9.35,1,1.5,.6,.8);
put('plant',0,9.5,9.5,0,.5,.5,.8);
const halo=fade(0xfff3cf,(g,w,h)=>{const q=g.createRadialGradient(64,64,6,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);},.4,true);
for(const x of[1.3,3.4,5.2,7.2,9])for(const z of[1.4,4,6.6,9]){const h=decal(halo,1.6,.9,x,2.98,z);h.rotation.x=Math.PI/2;}
