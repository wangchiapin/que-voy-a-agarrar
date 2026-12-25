/* ---------- 小吃店：廚房 z0~3、用餐區 z3~8、騎樓 z8~10（大馬路那邊） ---------- */
const ROOMS=[[['r_kitchen',0,9,0,3,0xd6d2c6,0xe6eee4],['r_dining',0,9,3,8,0xc4b49c,0xf8ecd2],['r_front',0,9,8,10,0xaaa79f,0xf1e3c8]],[]];
const ceil=new THREE.MeshBasicMaterial({color:0xd9d3c6});
const FLOOR={r_kitchen:'tiles',r_dining:'tiles',r_front:'stone'};
function floorSkin(key,fc,w,d,x,y,z){
  const t=TEX[FLOOR[key]||'planks'].clone();t.repeat.set(w/1.6,d/1.6);t.offset.set((x-w/2)/1.6%1,-(z+d/2)/1.6%1);t.needsUpdate=true;
  decal(toon(fc,t),w,d,x,y,z);
}
for(const [key,x0,x1,z0,z1,fc] of ROOMS[0]){box(x1-x0,.1,z1-z0,fc,(x0+x1)/2,-.05,(z0+z1)/2);floorSkin(key,fc,x1-x0,z1-z0,(x0+x1)/2,.002,(z0+z1)/2);}
box(60,.1,60,0x8d9096,4.5,-.2,5);
box(9,.1,10,0,4.5,H+.05,5).material=ceil;
const roomColor=(f,x,z)=>{const r=ROOMS[f].find(r=>x>r[1]&&x<r[2]&&z>r[3]&&z<r[4]);return r?r[6]:0xdcd3c3;};
const WAIN={r_dining:[0xc98a62,0x8b4a34],r_kitchen:[0xd6ecee,0x8fb3bd]};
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
        if(px<0||px>9||pz<0||pz>10)continue;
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
wall(0,'x',0,0,9);wall(0,'z',0,0,8);wall(0,'z',9,0,8);
wall(0,'x',8,0,9,[[4.5,5.4]]);             // 店面大開口
wall(0,'x',10,0,9,[],1.0);                 // 騎樓外的矮牆
wall(0,'z',0,8,10,[],1.0);wall(0,'z',9,8,10,[],1.0);

function item(key,x,z,up,rot,model){put(key,0,x,z,rot||0,.1,.1,up+.05,{up,pass:true,small:true,model});}
function deco(model,x,z,up,rot){put(model,0,x,z,rot||0,.1,.1,0,{up,pass:true,silent:true});}
/* 招牌、菜單 */
put('signboard',0,4.5,8.14,0,3.4,.1,2.6,{pass:true});
put('menu',0,8.9,5.6,3,1.76,.08,1.85,{pass:true});
/* 櫃台（右邊留走道進廚房） */
put('counter',0,3.1,3.0,0,6.0,.64,.6,{arg:6.0});
const CT=.87;
item('register',5.6,2.98,CT);item('coins',5.15,3.12,CT);item('money',4.85,3.1,CT);item('receipt',5.95,3.15,CT);
item('ordersheet',4.5,3.1,CT);item('bag',4.05,2.95,CT);item('togo',3.6,3.05,CT);deco('togo',3.6,3.05,CT+.075);item('straw',3.15,2.95,CT);
/* 櫃台上做好的菜 */
item('egg',2.55,3.08,CT);item('tofu',2.05,3.08,CT);item('greens',1.55,3.08,CT);item('steamer',.55,2.95,CT);
/* 廚房 */
put('counter',0,3.6,.4,0,5.0,.64,.6,{arg:5.0,silent:true});
put('sink',0,1.7,.4,0,.7,.46,1.0,{pass:true});
item('board',2.55,.45,.87);
item('knife',3.0,.45,.87);
put('stove',0,3.9,.4,0,.75,.5,.95,{pass:true});
put('hood',0,4.3,.36,0,.9,.5,1.75,{pass:true});
item('wok',3.72,.4,.93);item('souppot',4.95,.42,.87);item('turner',4.45,.55,.87);
put('ricecooker',0,5.7,.4,0,.36,.36,1.05,{pass:true});
put('fridge',0,7.4,.5,0,.8,.7,1.3);
put('gas',0,8.5,.45,0,.4,.4,.5);
put('apron',0,8.9,1.7,3,.4,.08,1.2,{pass:true});
put('trash',0,8.55,2.5,0,.36,.36,.4);
/* 用餐區：六張桌子 */
const TX=[1.6,4.5,7.0],TZ_=[4.45,6.6],TT=.765;
TZ_.forEach((z,r)=>TX.forEach((x,c)=>{
  put('table',0,x,z,0,.9,.9,.7,{model:'stable'});
  for(const[dx,dz]of[[0,-.6],[0,.6]])put('stool',0,x+dx+((r+c)%3-1)*.05,z+dz,0,.34,.34,.45);
}));
const on=(key,c,r,dx,dz,rot)=>item(key,TX[c]+dx,TZ_[r]+dz,TT,rot);
/* 調味料放每桌後排中間，菜放前面 */
for(let r=0;r<2;r++)for(let c=0;c<3;c++){deco('holder',TX[c]-.3,TZ_[r]-.3,TT);deco('soysauce',TX[c]-.17,TZ_[r]-.32,TT);}
item('holder',TX[0]-.3,TZ_[1]-.3,TT);item('soysauce',TX[0]-.17,TZ_[1]-.32,TT);
on('chili',0,1,-.05,-.32);on('vinegar',0,1,.07,-.32);on('toothpick',0,1,.2,-.32);on('tissue',0,1,.3,-.05);
on('noodle',0,1,0,.14);on('chopsticks',0,1,.2,.15);on('spoon',0,1,-.2,.15);
on('braised',1,1,-.18,.12);on('meatball',1,1,.16,.08);on('cup',1,1,.32,-.18);
on('dumpling',2,1,0,.1);on('plate',2,1,-.28,.05);
on('boba',1,0,.12,.12);on('bowl',1,0,-.14,.08);
on('greens',0,0,0,.08);on('noodle',2,0,-.12,.05);on('boba',2,0,.2,.14);
/* 牆邊、天花板 */
put('drinkfridge',0,8.6,3.75,3,.9,.6,1.2);
for(const z of[4.3,6.6])put('window',0,.1,z,1,2.14,.14,1.55,{pass:true,arg:'big'});
put('tv',0,8.86,7.2,3,1.35,.16,2.1,{pass:true,up:.95});
put('clock',0,8.9,4.55,3,.5,.1,2.55,{up:.6,pass:true});
put('calendar',0,.09,3.45,1,.4,.06,1.55,{up:1.55,pass:true});
put('ac',0,6.6,7.82,2,1.0,.25,2.35,{pass:true});
for(const x of[2.8,6.2])put('fan',0,x,5.5,0,1.0,1.0,2.65,{up:2.62,pass:true,model:'ceilfan'});
for(const x of[2,4.5,7])for(const z of[1.5,4.5,7,9])put('light',0,x,z,0,1.2,.2,2.9,{up:2.9,pass:true,silent:true});
/* 騎樓 */
put('scooter',0,1.4,9.35,1,1.5,.6,.8);
put('plant',0,8.5,9.5,0,.5,.5,.8);
put('plant',0,8.5,8.45,0,.5,.5,.8);
put('umbrella',0,7.6,8.3,0,.3,.3,.7);
const halo=fade(0xfff3cf,(g,w,h)=>{const q=g.createRadialGradient(64,64,6,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,w,h);},.4,true);
for(const x of[2,4.5,7])for(const z of[1.5,4.5,7,9]){const h=decal(halo,1.8,.9,x,2.98,z);h.rotation.x=Math.PI/2;}
