// Engine của kit AI cho CEO. Mọi vị trí, độ mờ, trạng thái là hàm của t (giây, tính từ đầu cảnh): render(t) chụp ở
// khung nào cũng ra đúng một hình. Không dùng đồng hồ thật, không CSS animation, không requestAnimationFrame.
// page.py chèn trước file này: CAM (keyframe camera), SL (trượt vào/ra), TK (tokens thời gian, đường cong, màu).

// ---------------------------------------------------------------- toán và đường cong
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,p)=>a+(b-a)*p;
const pr=(t,a,d)=>clamp((t-a)/Math.max(d,1e-6));        // tiến độ 0..1 của một chặng bắt đầu ở a, dài d
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;        // chậm vào chậm ra (bậc ba)
const eo=x=>1-Math.pow(1-x,3);                          // chậm dần
const ei=x=>x*x*x;                                      // nhanh dần
const back=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);};   // vượt đà rồi về
// lò xo chuẩn (design system, 04/11): nhe (không quá đà), gon (4%), nay (10%, mức tối đa luật 20). Camera không dùng lò xo.
// spring(u, 'gon'): vị trí 0 → 1 sau u giây kể từ lúc bắt đầu, dao động tắt dần quanh 1.
const SPR={};for(const k in (TK.spring||{})){const [r,os]=TK.spring[k];const l=Math.log(Math.max(os,1e-9));
  SPR[k]={w:2*Math.PI/r,z:os<=0?1:-l/Math.sqrt(Math.PI*Math.PI+l*l)};}
function spring(u,k){if(u<=0)return 0;const S=SPR[k||'gon']||{w:2*Math.PI/0.42,z:0.716},w=S.w,z=S.z;
  if(z>=0.999)return 1-Math.exp(-w*u)*(1+w*u);const wd=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*u)*(Math.cos(wd*u)+z*w/wd*Math.sin(wd*u));}
function springTo(t,a,from,to,k){return from+(to-from)*spring(t-a,k);}
function bez(x1,y1,x2,y2){                              // cubic-bezier như CSS
  const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
  const X=s=>((ax*s+bx)*s+cx)*s, Y=s=>((ay*s+by)*s+cy)*s, dX=s=>(3*ax*s+2*bx)*s+cx;
  return x=>{if(x<=0)return 0;if(x>=1)return 1;let s=x;for(let i=0;i<8;i++){const e=X(s)-x,d=dX(s);if(Math.abs(e)<1e-6)break;if(Math.abs(d)<1e-6)break;s-=e/d;}
    if(Math.abs(X(s)-x)>1e-4){let lo=0,hi=1;s=x;for(let i=0;i<30;i++){if(X(s)<x)lo=s;else hi=s;s=(lo+hi)/2;}}return Y(s);};}
const easeA=bez(...TK.ease['ease-a']), easeB=bez(...TK.ease['ease-b']), easeC=bez(...TK.ease['ease-c']), easeD=bez(...TK.ease['ease-d']);
const EASES={io:io,eo:eo,ei:ei,a:easeA,b:easeB,c:easeC,d:easeD,lin:x=>x};
// thang nhịp (design system): độ dài lấy từ đây, không tự đặt
const T_STAGGER=TK.time['t-stagger'], T_MORPH=TK.time['t-morph'], T_SWAP=TK.time['t-swap'], T_ENTER=TK.time['t-enter'],
      T_CAMERA=TK.time['t-camera'], T_HOLD_END=TK.time['t-hold-end'], T_HIGHLIGHT=TK.time['t-highlight'], T_TEXT_A=TK.time['t-text-a'],
      T_TEXT_B=TK.time['t-text-b'], T_TEXT_C=TK.time['t-text-c'], T_BREATHE=TK.time['t-breathe'], T_BULB=TK.time['t-bulb'];
const $=id=>document.getElementById(id);

// ---------------------------------------------------------------- vào, ra, đổi
function vin(id,t,a,d=T_ENTER,dy=26){const e=$(id);if(!e)return;const p=eo(pr(t,a,d));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*dy}px)`;}
function pop(id,t,a,d=T_ENTER,k='nay'){const e=$(id);if(!e)return;const x=pr(t,a,d);const s=t<=a?0.6:0.6+0.4*spring(t-a,k);e.style.opacity=clamp(x*3);e.style.transform=`scale(${s})`;}   // cú bật vào khung: lò xo nảy, đỉnh 1,04
function dim(id,t,a,d=0.4,to=TK.dim,base=1){const e=$(id);if(!e)return;const p=io(pr(t,a,d));e.style.opacity=lerp(base,to,p);}
function fadeout(id,t,a,d=0.35){const e=$(id);if(!e)return;e.style.opacity=1-io(pr(t,a,d));}
function draw(id,t,a,d){const e=$(id);if(!e)return;e.style.strokeDashoffset=1-io(pr(t,a,d));}          // nét tự vẽ (pathLength=1)
function grow(id,t,a,d=0.35){const e=$(id);if(!e)return;e.style.transform=`scaleX(${eo(pr(t,a,d))})`;}
function strike(id,t,a,d=0.35){const e=$(id);if(!e)return;e.style.transformOrigin='0 50%';e.style.transform=`scaleX(${eo(pr(t,a,d))})`;}
function place(id,x,y,s=1,o=1){const e=$(id);if(!e)return;e.style.left=x+'px';e.style.top=y+'px';const i=$(id+'_i');i.style.transform=`scale(${s})`;i.style.opacity=o;}
function path(keys,t,ease=io){if(t<=keys[0][0])return keys[0][1];for(let i=1;i<keys.length;i++){const[a,va]=keys[i-1],[b,vb]=keys[i];if(t<=b)return lerp(va,vb,ease(pr(t,a,b-a)));}return keys[keys.length-1][1];}
// mép trước mờ, quét từ trái sang (luật 18): thẻ, dòng trong luồng việc
function wipe(id,t,a,d=T_ENTER,dx=18){const e=$(id);if(!e)return;const p=pr(t,a,d),q=eo(p);
  if(p>=1){e.style.webkitMaskImage='none';e.style.maskImage='none';e.style.filter='none';e.style.opacity=1;e.style.transform='none';return;}
  const X=lerp(-25,125,q);const m=`linear-gradient(90deg,#000 ${X-25}%,rgba(0,0,0,0) ${X}%)`;
  e.style.webkitMaskImage=m;e.style.maskImage=m;e.style.filter=`blur(${(1-q)*5}px)`;e.style.opacity=p>0?1:0;e.style.transform=`translateX(${(1-q)*dx}px)`;}
function unblur(id,t,a,d=T_SWAP){const e=$(id);if(!e)return;const p=io(pr(t,a,d));e.style.opacity=1-p;e.style.filter=`blur(${p*5}px)`;}
// đổi trạng thái chữ tại chỗ (luật 12, 14): chữ cũ mờ đi, chữ mới quét vào, chồng nhau 2 khung
function swapWords(pid,t,a){unblur(pid+'a',t,a);wipe(pid+'b',t,a+T_SWAP-2/24,T_SWAP+4/24,10);}

// ---------------------------------------------------------------- chấm AI, dấu tích, dây
function dots(t){document.querySelectorAll('.blob').forEach(g=>{const d=+g.dataset.dur,s=+g.dataset.sense,c=+g.dataset.c;g.setAttribute('transform',`rotate(${360*s*(t%d)/d} ${c} ${c})`);});}
// chấm AI thở (1,00 → 1,025), phồng một nhịp ở s (nhận việc, luật 22)
function breathe(id,t,s){const b=$(id+'_b');if(!b)return;const sw=s!==undefined?0.12*Math.sin(Math.PI*pr(t,s,0.5)):0;
  b.style.transform=`scale(${1+0.025*Math.sin(2*Math.PI*t/T_BREATHE)+sw})`;}
function tickAt(id,t,a){const e=$(id);if(!e)return;const c=e.querySelector('.tkc'),p=e.querySelector('.tkp');const x=pr(t,a,0.35);
  c.style.transform=`scale(${x<=0?0:spring(t-a,'nay')})`;p.style.strokeDashoffset=1-io(pr(t,a+0.12,0.28));e.style.opacity=x>0?1:0;}
// chấm AI nhỏ → dấu tích (biến hình 5 khung, luật 13)
function doneAt(pre,i,t,a){const d=$(pre+'d'+i);if(!d)return;const k=io(pr(t,a,T_MORPH));d.style.opacity=1-k;d.style.transform=`scale(${1-0.5*k})`;breathe(pre+'d'+i,t);tickAt(pre+'tk'+i,t,a+1/24);}
// chấm dữ liệu chạy trước trên dây, dây vẽ theo sau (luật 11)
function run(cid,pid,t,a,d,drawIt=true){const pth=$(pid);if(!pth)return;const L=pth.getTotalLength();const p=pr(t,a,d);const q=io(p);if(drawIt)draw(pid,t,a,d);
  const pt=pth.getPointAtLength(q*L);place(cid,pt.x,pt.y,1,p>0&&p<1?1:0);}
function runBack(cid,pid,t,a,d){const pth=$(pid);if(!pth)return;const L=pth.getTotalLength();const p=pr(t,a,d);const pt=pth.getPointAtLength((1-io(p))*L);place(cid,pt.x,pt.y,1,p>0&&p<1?1:0);}
// dòng hạt chạy đều trên một đường (id prefix0..n-1) từ a tới b; period = giây mỗi lượt
function stream(prefix,n,pathId,t,a,b,period){const pth=$(pathId);if(!pth)return;const L=pth.getTotalLength();
  for(let k=0;k<n;k++){const c=$(prefix+k);const u=t-a-k*period/n;
    if(u<0){c.style.opacity=0;continue;}
    const trip=Math.floor(u/period), tripB=Math.floor((b-a-k*period/n)/period);
    if(trip>tripB){c.style.opacity=0;continue;}
    const ph=(u/period)%1;const p=pth.getPointAtLength(ph*L);
    c.setAttribute('cx',p.x);c.setAttribute('cy',p.y);c.style.opacity=Math.min(1,ph/0.12,(1-ph)/0.12);}}

// ---------------------------------------------------------------- chữ (ChuHien A, B, C; không gõ từng ký tự)
function textA(id,t,a){vin(id,t,a,T_TEXT_A,28);}                                       // A: cả dòng hiện lên
function textB(prefix,n,t,times){for(let i=0;i<n;i++){const e=$(prefix+i);if(!e)continue;const p=eo(pr(t,times[i],T_TEXT_B));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*22}px)`;}}   // B: từng chữ theo giọng
function textC(id,t,a){const e=$(id+'_i');if(!e)return;e.style.transform=`translateY(${(1-easeD(pr(t,a,T_TEXT_C)))*115}%)`;}    // C: trồi lên từ mép che
function mup(id,t,a,d=0.7){const e=$(id+'_i');if(!e)return;e.style.transform=`translateY(${(1-eo(pr(t,a,d)))*130}%)`;}       // chữ trong mask: vào từ dưới
function mout(id,t,a,d=0.3){if(t<a)return;const e=$(id+'_i');if(e)e.style.transform=`translateY(${-160*ei(pr(t,a,d))}%)`;}    // ra qua mép trên
function wup(pre,n,t,a,gap=0.09,d=0.7,from=0){for(let i=0;i<n;i++)mup(pre+(from+i),t,a+i*gap,d);}
function wout(pre,n,t,a,gap=0.04,d=0.3,from=0){for(let i=0;i<n;i++)mout(pre+(from+i),t,a+i*gap,d);}
// làm nổi: chữ đổi từ ink sang primary đúng lúc giọng đọc tới chữ đó
function highlight(id,t,a,d=T_HIGHLIGHT){const e=$(id);if(!e)return;const p=io(pr(t,a,d));
  const A=TK.rgb.ink,B=TK.rgb.primary;e.style.color=`rgb(${A.map((v,i)=>Math.round(lerp(v,B[i],p))).join(',')})`;}
function mark(id,t,a,d=0.7){const e=$(id);if(e)e.style.transform=`rotate(-0.8deg) scaleX(${easeC(pr(t,a,d))})`;}   // marker quẹt sau chữ
function neqAt(pid,t,a,c){
  for(let k=0;k<4;k++){const row=k<2?0:0.1, p=eo(pr(t,a+row,0.4)), h=k%2?clamp(p*2-1):clamp(p*2);
    const e=$(pid+'b'+k); e.setAttribute('stroke-dashoffset',40*(1-h)); e.style.opacity=h>0.01?1:0;}
  const q=eo(pr(t,c,0.25));
  for(const s of ['ko','sh']){const e=$(pid+s), L=+e.getAttribute('stroke-dasharray').split(' ')[0]; e.setAttribute('stroke-dashoffset',L*(1-q)); e.style.opacity=q>0.01?1:0;}}

// ---------------------------------------------------------------- thẻ đặc biệt
function memoTab(pid,t,a){const e=$(pid+'_tab');if(!e)return;const p=pr(t,a,0.42);const y=p<=0?-110:(p<1?-110+110*back(p):0);e.style.transform=`translateY(${y}%)`;}
function memoQ(pid,t,a){const e=$(pid+'_q');if(!e)return;const p=pr(t,a,0.45);e.style.transform=`scale(${p<=0?0:(p<1?back(p):1)})`;}
function clockRun(pid,turns){const m=$(pid+'_m'),h=$(pid+'_h');if(!m)return;m.setAttribute('transform',`rotate(${360*turns} 24 27)`);h.setAttribute('transform',`rotate(${30*turns} 24 27)`);}
// hiệu ứng đọc: dải primary mờ quét từ trên xuống trang; to = phần trang quét tới (1 = hết trang)
function readBand(id,t,a,d,to=1){const e=$(id);if(!e)return;const H=e.parentElement.clientHeight,h=e.clientHeight;const p=pr(t,a,d);
  e.style.top=lerp(-h,to*(H+h)-h,io(p))+'px';e.style.opacity=(p>0&&(p<1||to<1))?1:0;}
// AI đang trả lời: ba chấm nhấp nhô từ a tới b
function typingDots(pre,t,a,b){for(let k=0;k<3;k++){const e=$(pre+k);if(!e)continue;const on=t>=a&&t<b;
  e.style.opacity=on?1:0;e.style.transform=`translateY(${on?-10*Math.max(0,Math.sin(2*Math.PI*((t-a)/0.9-k*0.17))):0}px)`;}}

// ---------------------------------------------------------------- CEO và mascot
// Rig lưới (AD chọn 04/11): cả chân dung là một ảnh phủ lưới 48 × 72 điểm, mỗi điểm theo vài "ghim" với trọng số mềm,
// giống Puppet tool của After Effects. Không tách bộ phận, không có đường cắt ở cằm.
// act(u, t, beats, {ph, blink}): beats = [[kiểu, lúc, {dir, giu}]…]; kiểu: gat, gat2, lac, nghieng, nhin, ngac, chop, nguoi.
// Lúc đứng yên: thở và chớp mắt thưa (3,4–4,6 giây một lần, không chớp trong lúc đang diễn nhịp khác); blink:false để tắt.
const ACT={}, D2R=Math.PI/180;
function sst(a,b,x){const u=Math.min(1,Math.max(0,(x-a)/(b-a)));return u*u*(3-2*u);}
function actorInit(uid){
  const cv=$(uid+'_cv'), L=JSON.parse(cv.dataset.rig), img=$(uid+'_tx');
  const gl=cv.getContext('webgl2',{premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:true,alpha:true});
  const sh=(ty,src)=>{const s=gl.createShader(ty);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(s));return s;};
  const pr=gl.createProgram();
  gl.attachShader(pr,sh(gl.VERTEX_SHADER,'#version 300 es\nin vec2 p;in vec2 uv;uniform vec4 box;out vec2 v;void main(){v=uv;vec2 q=(p-box.xy)/box.zw;gl_Position=vec4(q.x*2.-1.,1.-q.y*2.,0,1);}'));
  gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,'#version 300 es\nprecision highp float;in vec2 v;uniform sampler2D s;out vec4 o;void main(){o=texture(s,v);}'));
  gl.linkProgram(pr);gl.useProgram(pr);
  // ảnh (SVG hay PNG) vẽ ra canvas cỡ rig trước rồi mới làm texture
  const off=document.createElement('canvas');off.width=L.W;off.height=L.H;off.getContext('2d').drawImage(img,0,0,L.W,L.H);
  const NX=48,NY=72,n=NX*NY,rest=new Float32Array(n*2),uv=new Float32Array(n*2);
  for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const k=j*NX+i;uv[2*k]=i/(NX-1);uv[2*k+1]=j/(NY-1);rest[2*k]=uv[2*k]*L.W;rest[2*k+1]=uv[2*k+1]*L.H;}
  const idx=new Uint16Array((NX-1)*(NY-1)*6);let m=0;
  for(let j=0;j<NY-1;j++)for(let i=0;i<NX-1;i++){const a=j*NX+i,b=a+1,c=a+NX,d=c+1;idx.set([a,b,c,b,d,c],m);m+=6;}
  const bp=gl.createBuffer(),bu=gl.createBuffer(),bi=gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER,bu);gl.bufferData(gl.ARRAY_BUFFER,uv,gl.STATIC_DRAW);
  const lu=gl.getAttribLocation(pr,'uv');gl.enableVertexAttribArray(lu);gl.vertexAttribPointer(lu,2,gl.FLOAT,false,0,0);
  gl.bindBuffer(gl.ARRAY_BUFFER,bp);gl.bufferData(gl.ARRAY_BUFFER,rest,gl.DYNAMIC_DRAW);
  const lp=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,bi);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx,gl.STATIC_DRAW);
  const tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tx);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,off);gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  gl.uniform4fv(gl.getUniformLocation(pr,'box'),L.box);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.viewport(0,0,cv.width,cv.height);
  return ACT[uid]={gl,bp,rest,pos:new Float32Array(n*2),n,L,ni:idx.length};
}
function actorDraw(uid,q){
  const A=ACT[uid]||actorInit(uid),L=A.L,r=A.rest,o=A.pos,gl=A.gl;
  const [px,py]=L.pivot,cr=Math.cos(q.tilt*D2R),sr=Math.sin(q.tilt*D2R),cl=Math.cos(q.lean*D2R),sl=Math.sin(q.lean*D2R);
  for(let k=0;k<A.n;k++){const x=r[2*k],y=r[2*k+1];let dx=0,dy=0;
    // nét mặt trượt trong khuôn mặt: quay (yaw), cúi ngẩng (pitch)
    const wf=1-sst(0.55,1.0,Math.hypot((x-L.face[0])/L.face[2],(y-L.face[1])/L.face[3]));
    dx+=q.yaw*L.yawPx*wf; dy+=q.pitch*L.pitchPx*wf;
    // mắt: chớp (khép dọc về tâm mắt), mở to
    for(const [ex,ey] of L.eyes){const we=1-sst(0.5,1,Math.hypot(x-ex,y-ey)/(L.re*2.1));
      if(we>0){dy+=-(y-ey)*q.blink*0.9*we;dx+=(x-ex)*q.wide*0.2*we;dy+=(y-ey)*q.wide*0.2*we;}}
    // mày nhướng
    for(const [bx,by] of L.brows){const wb=1-sst(0.6,1,Math.hypot((x-bx)/L.bw,(y-by)/L.bh));if(wb>0)dy-=q.brow*L.browPx*wb;}
    const hx=x+dx,hy=y+dy;
    // đầu: nghiêng quanh cổ, gật, quay nhẹ cả đầu; cổ uốn mềm theo trọng số
    const wh=1-sst(L.neck[0],L.neck[1],y);
    const rx=px+(hx-px)*cr-(hy-py)*sr+q.yaw*L.headYaw, ry=py+(hx-px)*sr+(hy-py)*cr+q.nod;
    let X=hx+(rx-hx)*wh,Y=hy+(ry-hy)*wh;
    // thở: thân phồng từ chân lên, vai nở nhẹ; nghiêng người quanh chân
    Y=L.H-(L.H-Y)*(1+q.br); X=L.cx+(X-L.cx)*(1+q.br*0.4);
    o[2*k]=L.cx+(X-L.cx)*cl-(Y-L.H)*sl; o[2*k+1]=L.H+(X-L.cx)*sl+(Y-L.H)*cl;}
  gl.bindBuffer(gl.ARRAY_BUFFER,A.bp);gl.bufferSubData(gl.ARRAY_BUFFER,0,o);
  gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawElements(gl.TRIANGLES,A.ni,gl.UNSIGNED_SHORT,0);
}
// khoá theo thời gian [[lúc, giá trị]…], nội suy mềm giữa các khoá
function kf(u,keys){if(u<=keys[0][0])return keys[0][1];for(let i=1;i<keys.length;i++){const [t1,v1]=keys[i],[t0,v0]=keys[i-1];
  if(u<=t1){const p=(u-t0)/(t1-t0||1);return v0+(v1-v0)*p*p*(3-2*p);}}return keys[keys.length-1][1];}
function beatLen(k,o){const h=(o&&o.giu)||0;return {gat:0.75,gat2:0.95,lac:0.92,nghieng:1.05+h,nhin:1.0+h,ngac:0.85+h,chop:0.2,nguoi:0.95+h}[k]||1;}
function hashS(s){let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))%9973;return h/9973;}
// chớp mắt thưa: mỗi 3,4–4,6 giây, rải theo hạt giống của nhân vật, bỏ những lần rơi vào lúc đang diễn nhịp khác
function autoBlink(t,seed,from,beats){const out=[];let x=(from===undefined?1.0:from)+seed*1.2,i=0;
  while(x<t+1){const busy=(beats||[]).some(([k,a,o])=>x>a-0.2&&x<a+beatLen(k,o));if(!busy)out.push(['chop',x]);
    x+=3.4+1.2*(((Math.sin(seed*12.9+i*78.2)*43758.5)%1+1)%1);i++;}return out;}
// nhịp diễn (luật 8, 19–22): lấy đà ~0,15 s, làm, dừng hơi quá đà; biên độ nhỏ
function actQ(t,beats,o){o=o||{};
  const q={br:0.012*(0.5-0.5*Math.cos(2*Math.PI*(t+(o.ph||0))/T_BREATHE)),lean:0,tilt:0,nod:0,pitch:0,yaw:0,blink:0,brow:0,wide:0};
  const all=o.blink===false?beats:beats.concat(autoBlink(t,hashS(o.seed||''),o.blinkFrom,beats));
  for(const [k,a,o0] of all){const u=t-a,b=o0||{},s=b.dir||1,h=b.giu||0;if(u<0)continue;
    if(k==='gat'){const p=kf(u,[[0,0],[0.15,-0.35],[0.36,1],[0.56,-0.15],[0.75,0]]);q.pitch+=p;q.nod+=p*16;}
    else if(k==='gat2'){const p=kf(u,[[0,0],[0.12,-0.3],[0.3,1],[0.45,0.1],[0.6,0.85],[0.78,-0.12],[0.95,0]]);q.pitch+=p;q.nod+=p*16;}
    else if(k==='lac'){const y=kf(u,[[0,0],[0.12,0.25],[0.28,-0.9],[0.46,0.8],[0.62,-0.45],[0.78,0.15],[0.92,0]]);q.yaw+=y;q.tilt+=y*1.2;}
    else if(k==='nghieng'){const e=0.6+h;q.tilt+=s*kf(u,[[0,0],[0.15,-0.8],[0.42,4.6],[0.6,4],[e,4],[e+0.45,0]]);
      q.brow+=kf(u,[[0,0],[0.42,0.7],[e,0.7],[e+0.45,0]]);q.yaw+=s*kf(u,[[0,0],[0.42,0.2],[e,0.2],[e+0.45,0]]);}
    else if(k==='nhin'){const e=0.55+h,y=kf(u,[[0,0],[0.12,-0.2],[0.4,0.95],[0.55,0.85],[e,0.85],[e+0.45,0]]);q.yaw+=s*y;q.tilt+=s*y*1.2;}
    else if(k==='ngac'){const e=0.45+h;q.brow+=kf(u,[[0,0],[0.1,-0.2],[0.3,1.1],[0.45,1],[e,1],[e+0.4,0]]);
      q.wide+=kf(u,[[0,0],[0.3,1],[e,1],[e+0.4,0]]);const p=kf(u,[[0,0],[0.1,0.25],[0.3,-0.5],[0.45,-0.4],[e,-0.4],[e+0.4,0]]);q.pitch+=p;q.nod+=p*14;}
    else if(k==='chop'){q.blink+=kf(u,[[0,0],[0.06,1],[0.1,1],[0.2,0]]);}
    else if(k==='nguoi'){const e=0.5+h;q.lean+=s*kf(u,[[0,0],[0.15,1.2],[0.4,-3],[0.5,-2.6],[e,-2.6],[e+0.45,0]]);}}
  q.blink=Math.min(1,q.blink);return q;}
function act(u,t,beats,o){o=o||{};actorDraw(u,actQ(t,beats||[],Object.assign({seed:u},o)));}
// tương thích cảnh dựng trước 0.5.0: rig(u, t, {tilt, nod 0–1, shake (độ, từ shakeAt), lean})
function rig(u,t,o){o=o||{};const q=actQ(t,[],{seed:u});const nd=o.nod||0,sh=o.shake||0;
  q.tilt+=(o.tilt||0)+sh*0.3;q.nod+=16*nd;q.pitch+=nd;q.yaw+=sh/4*0.9;q.lean+=o.lean||0;actorDraw(u,q);}
function shakeAt(t,a,d=0.65,amp=4){const p=pr(t,a,d);return (p>0&&p<1)?amp*Math.sin(2*Math.PI*2*p)*(1-p):0;}
function bump(t,a,d=0.4){return Math.sin(Math.PI*pr(t,a,d));}
function walk(t,a,d,dist){const w=pr(t,a,d);return [dist*(1-(eo(w)+0.05*Math.sin(Math.PI*clamp((w-0.6)/0.4)))), -10*Math.abs(Math.sin(Math.PI*3*w))*(1-w)];}
function leanAt(t,a,hold,deg=-3){return 1.5*Math.sin(Math.PI*pr(t,a,0.25))*Math.sign(-deg)+deg*io(pr(t,a+0.22,0.25))*(1-io(pr(t,a+0.22+hold,0.45)));}
// mascot: chui lên từ mép dưới (a), chìm xuống (sink); bóng đèn sáng trong các đoạn nói (speak); tư thế b từ swap
function mascotAt(id,t,x,y,o){o=o||{};const up=pr(t,o.a||0,0.55), dn=o.sink!==undefined?ei(pr(t,o.sink,0.5)):0;
  const yy=y+620*(1-eo(up))+620*dn;
  const ov=up>0&&up<1?-16*Math.sin(Math.PI*clamp((up-0.5)/0.5)):0;
  const bob=6*Math.sin(2*Math.PI*t/T_BREATHE);
  place(id,x,yy+ov+bob,1,up>0?1:0);
  let g=0; for(const [a,b] of (o.speak||[])){if(t>=a&&t<=b){g=Math.max(g,0.55+0.45*Math.abs(Math.sin(Math.PI*(t-a)/T_BULB*2)));}
    else if(t>b&&t<b+0.4){g=Math.max(g,0.55*(1-(t-b)/0.4));}}
  $(id+'g').style.opacity=g;
  const sw=o.swap!==undefined?clamp((t-o.swap)/0.1):0, un=o.unswap!==undefined?clamp((t-o.unswap)/0.1):0;
  $(id+'b').style.opacity=sw*(1-un); $(id+'a').style.opacity=1-sw*(1-un);
  {const gl=$(id+'g'), k=sw*(1-un); gl.style.transform=`translate(${(+gl.dataset.dx||0)*k}px,${(+gl.dataset.dy||0)*k}px)`;}
  const nod=o.nod!==undefined?Math.sin(Math.PI*pr(t,o.nod,0.45)):0, push=o.swap!==undefined?Math.sin(Math.PI*pr(t,o.swap-0.1,0.5)):0;
  $(id+'_i').style.transformOrigin='50% 95%';
  $(id+'_i').style.transform=`rotate(${(o.dir||1)*(4*nod+3*push)}deg) translateX(${(o.dir||1)*14*push}px)`;}

// ---------------------------------------------------------------- camera, mép, vùng đầu, chuyển cảnh
// mỗi khóa đi từ trạng thái trước trong d giây; e = đường cong (a, b, c, d, io, eo, ei); es = riêng cho scale ('exp' = zoom đều)
function camAt(t){let c={x:CAM[0].x,y:CAM[0].y,s:CAM[0].s};for(let i=1;i<CAM.length;i++){const k=CAM[i];const q=pr(t,k.t,k.d||T_CAMERA);
  const p=(EASES[k.e]||easeA)(q), ps=(EASES[k.es]||EASES[k.e]||easeA)(q);
  c={x:lerp(c.x,k.x,p),y:lerp(c.y,k.y,p),s:k.es==='exp'?c.s*Math.pow(k.s/c.s,ei(q)):lerp(c.s,k.s,ps)};}return c;}
let EF=[];
function initEF(){EF=[];document.querySelectorAll('.ef').forEach(e=>{let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  e.querySelectorAll('*').forEach(c=>{if(c.closest('.efskip'))return;const r=c.getBoundingClientRect();if(r.width*r.height>0){x0=Math.min(x0,r.left);y0=Math.min(y0,r.top);x1=Math.max(x1,r.right);y1=Math.max(y1,r.bottom);}});
  if(x1>x0&&y1>y0)EF.push([e,x0,y0,x1-x0,y1-y0]);});}
// vật bị mép khung cắt thì mờ theo phần còn thấy (thứ cố ý tràn thì tràn hẳn ra ngoài)
function edge(tx,ty,s){for(const [e,x,y,w,h] of EF){if(w*h>0.75*1920*1080){e.style.opacity=1;continue;}const X0=x*s+tx,Y0=y*s+ty,X1=X0+w*s,Y1=Y0+h*s;
  const iw=Math.max(0,Math.min(X1,1920)-Math.max(X0,0)),ih=Math.max(0,Math.min(Y1,1080)-Math.max(Y0,0));const vis=(iw*ih)/((X1-X0)*(Y1-Y0));
  e.style.opacity=1-io(clamp((1-vis-0.02)/0.18));}}
// khung chuyển mục (luật 7): ô màu nhấn giãn thành dải rồi phủ kín khung
function flood(boxId,t,a,d=0.65){let f=$('floodv');if(!f){f=document.createElement('div');f.id='floodv';f.style.cssText='position:absolute;z-index:99;background:'+TK.accent;$('st').appendChild(f);}
  if(t<a){f.style.display='none';return;}const r=$(boxId).getBoundingClientRect(),s=$('st').getBoundingClientRect();const p=clamp((t-a)/d);
  const x=r.left-s.left,y=r.top-s.top,w=r.width,h=r.height;const k1=easeA(clamp(p/0.5)),k2=easeB(clamp((p-0.45)/0.55));
  const x0=x*(1-k1),x1=(x+w)+(1920-x-w)*k1,y0=y*(1-k2),y1=(y+h)+(1080-y-h)*k2;
  f.style.display='block';f.style.left=x0+'px';f.style.top=y0+'px';f.style.width=(x1-x0)+'px';f.style.height=(y1-y0)+'px';f.style.borderRadius=(14*(1-k2))+'px';}
// vùng đầu (luật bố cục 3): nhãn cảnh, tiêu đề nhóm nằm trên màn hình, không theo camera, nhưng trượt cùng cảnh
function initHUD(){const h=document.createElement('div');h.id='hud';h.style.cssText='position:absolute;left:0;top:0;width:1920px;height:1080px;z-index:40;pointer-events:none';$('st').appendChild(h);document.querySelectorAll('#world .hud').forEach(e=>h.appendChild(e));}
const SLIDE=0.6;
function slideAt(t){if(!SL)return 0;let s=SL.in?(1-io(pr(t,0,SLIDE)))*1920:0;if(SL.out&&t>=SL.dur)s=-1920*io(pr(t,SL.dur,SLIDE));return s;}
// ---------------------------------------------------------------- chuyển bố cục (luật 13, 19, 21; lò xo gon)
// Các khối đặt bằng P(id, x, y, …) (anchor C) ở bố cục đầu. flipAt(ids, t, lúc, bố_cục_sau, {lo, tre, cong, lay_da}) dời chính các
// khối đó sang bố cục sau: lệch nhau t-stagger, theo lò xo, đi vòng cung (cong lên), lấy đà khi quãng dài hơn 200 px.
// bố_cục_sau: {kieu:'hang'|'cot'|'luoi'|'chong'|'tu_do', cx, cy, gap, cot, o_rong, o_cao, s, xoay, vi_tri:[[x,y,s,độ]…]}
// Thứ tự trong ids là thứ tự trong bố cục sau (xếp lại = đưa ids theo thứ tự mới). Gọi nối tiếp được: flipAt(ids,t,a2,C,{tu:B}).
const LAYH={};
function layHome(id){if(!LAYH[id]){const P=$(id).closest('.P');LAYH[id]=[parseFloat(P.style.left),parseFloat(P.style.top),1,0];}return LAYH[id];}
function layoutOf(ids,S){S=S||{};ids.forEach(layHome);const k=S.kieu||'hang',gap=S.gap===undefined?40:S.gap,cx=S.cx===undefined?960:S.cx,cy=S.cy===undefined?540:S.cy,sc=S.s||1,out={};
  const sz=ids.map(id=>{const a=$(id);return [a.offsetWidth*sc,a.offsetHeight*sc];});
  if(k==='hang'||k==='cot'){const H=k==='hang';let p=(H?cx:cy)-(sz.reduce((m,[w,h])=>m+(H?w:h),0)+gap*(ids.length-1))/2;
    ids.forEach((id,i)=>{const [w,h]=sz[i],c=p+(H?w:h)/2;out[id]=H?[c,cy,sc,0]:[cx,c,sc,0];p+=(H?w:h)+gap;});}
  else if(k==='luoi'){const cols=S.cot||3,rows=Math.ceil(ids.length/cols),cw=S.o_rong||Math.max(...sz.map(s=>s[0])),ch=S.o_cao||Math.max(...sz.map(s=>s[1]));
    const W=cols*cw+(cols-1)*gap,Hh=rows*ch+(rows-1)*gap;
    ids.forEach((id,i)=>{const r=Math.floor(i/cols),c=i%cols,n=Math.min(cols,ids.length-r*cols),off=(cols-n)*(cw+gap)/2;
      out[id]=[cx-W/2+off+c*(cw+gap)+cw/2,cy-Hh/2+r*(ch+gap)+ch/2,sc,0];});}
  else if(k==='chong'){const dx=S.dx===undefined?16:S.dx,dy=S.dy===undefined?-14:S.dy,rot=S.xoay||[-4,3,-2,5,-1,4];
    ids.forEach((id,i)=>{out[id]=[cx+dx*(i-(ids.length-1)/2),cy+dy*(i-(ids.length-1)/2),sc,rot[i%rot.length]];});}
  else if(k==='tu_do'){ids.forEach((id,i)=>{const p=S.vi_tri[i];out[id]=[p[0],p[1],p[2]||sc,p[3]||0];});}
  return out;}
const LAYC={};
function flipAt(ids,t,a,S,o){o=o||{};const key=JSON.stringify([ids,S]);if(!LAYC[key])LAYC[key]=layoutOf(ids,S);const B=LAYC[key];
  let A0=null;if(o.tu){const k2=JSON.stringify([ids,o.tu]);if(!LAYC[k2])LAYC[k2]=layoutOf(ids,o.tu);A0=LAYC[k2];}
  if(t<a-0.2&&!o.tu)return;
  ids.forEach((id,i)=>{const A=A0?A0[id]:layHome(id),T=B[id],a0=a+(o.tre===undefined?T_STAGGER:o.tre)*i,u=t-a0;if(A0&&t<a-0.2)return;
    const p=spring(u,o.lo||'gon'),dx=T[0]-A[0],dy=T[1]-A[1],dist=Math.hypot(dx,dy);let ax=0,ay=0,ps=0;
    if(o.lay_da!==false&&dist>200&&u<0&&u>-3/24){const b=Math.sin(Math.PI*(1+u/(3/24)));ax=-dx/dist*10*b;ay=-dy/dist*10*b;ps=-0.035*b;}
    let nx=0,ny=0;if(dist>1){nx=-dy/dist;ny=dx/dist;if(ny>0||(ny===0&&i%2)){nx=-nx;ny=-ny;}}
    const c=(o.cong===undefined?0.06:o.cong)*dist*Math.sin(Math.PI*clamp(p));
    const P=$(id).closest('.P');P.style.left=(A[0]+dx*p+ax+nx*c)+'px';P.style.top=(A[1]+dy*p+ay+ny*c)+'px';
    P.style.transformOrigin='0 0';P.style.transform=`scale(${lerp(A[2],T[2],p)+ps}) rotate(${lerp(A[3],T[3],p)}deg)`;
    // hộp mờ theo mép (edge) đi theo khối
    const ef=EF.find(f=>f[0]===P);if(ef){const H=layHome(id);if(!ef.o)ef.o=[ef[1],ef[2],ef[3],ef[4],H[0],H[1]];const s=lerp(A[2],T[2],p);
      const X=parseFloat(P.style.left),Y=parseFloat(P.style.top);ef[3]=ef.o[2]*s;ef[4]=ef.o[3]*s;ef[1]=X+(ef.o[0]-ef.o[4])*s;ef[2]=Y+(ef.o[1]-ef.o[5])*s;}});}
// ---------------------------------------------------------------- lớp shader (kit 0.7.0; shaders.py)
// Một ngữ cảnh WebGL2 dùng chung cho mọi lớp shader (trình duyệt chỉ cho khoảng 16 ngữ cảnh mỗi trang): vẽ ở canvas ẩn rồi chép
// sang canvas 2D của từng lớp. shade(u, t, {u_ten: số | [x, y…] | [[x, y, r]…]}) vẽ lại lớp u; chấm AI (.gldot) tự vẽ mỗi khung.
const GLX={gl:null,cv:null,prog:{},tex:{}};
function glx(){if(GLX.gl)return GLX.gl;const cv=document.createElement('canvas');cv.width=8;cv.height=8;
  const gl=cv.getContext('webgl2',{premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false,alpha:true});
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.disable(gl.BLEND);
  GLX.cv=cv;GLX.gl=gl;return gl;}
function glProg(key,src){if(GLX.prog[key])return GLX.prog[key];const gl=glx();
  const mk=(ty,s)=>{const o=gl.createShader(ty);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error('shader '+key+': '+gl.getShaderInfoLog(o));return o;};
  const pg=gl.createProgram();gl.attachShader(pg,mk(gl.VERTEX_SHADER,'#version 300 es\nin vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));
  gl.attachShader(pg,mk(gl.FRAGMENT_SHADER,src));gl.bindAttribLocation(pg,0,'p');gl.linkProgram(pg);
  if(!gl.getProgramParameter(pg,gl.LINK_STATUS))throw new Error('shader '+key+': '+gl.getProgramInfoLog(pg));
  return GLX.prog[key]={pg,loc:{}};}
function glTex(key,im){if(GLX.tex[key])return GLX.tex[key];const gl=glx(),tx=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return GLX.tex[key]=tx;}
function glDraw(P,dst,w,h,t,U,tx){const gl=glx(),W=dst.width,H=dst.height;
  if(GLX.cv.width<W||GLX.cv.height<H){GLX.cv.width=Math.max(GLX.cv.width,W);GLX.cv.height=Math.max(GLX.cv.height,H);}
  gl.useProgram(P.pg);gl.viewport(0,0,W,H);
  const set=(k,v)=>{let L=P.loc[k];if(L===undefined)L=P.loc[k]=gl.getUniformLocation(P.pg,k);if(L===null)return;
    if(typeof v==='number')gl.uniform1f(L,v);else if(Array.isArray(v[0]))gl['uniform'+v[0].length+'fv'](L,new Float32Array(v.flat()));else gl['uniform'+v.length+'fv'](L,new Float32Array(v));};
  set('u_t',t);set('u_size',[w,h]);set('u_px',W/w);for(const k in (U||{}))set(k,U[k]);
  if(tx){gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tx);const L=gl.getUniformLocation(P.pg,'u_tex');if(L)gl.uniform1i(L,0);}
  gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.TRIANGLES,0,3);
  const c=dst.getContext('2d');c.clearRect(0,0,W,H);c.drawImage(GLX.cv,0,GLX.cv.height-H,W,H,0,0,W,H);}
function shade(u,t,U){const cv=$(u+'_sh'),im=$(u+'_tx');glDraw(glProg(u,$(u+'_fs').textContent),cv,+cv.dataset.w,+cv.dataset.h,t,U,im?glTex(u,im):null);}
// chấm AI bằng shader: vẽ mọi .gldot đang hiện mỗi khung; dotWork(id, lúc nhận việc, lúc xong) cho hạt bay ra rồi tan
let GLD=null;
function dotWork(id,a,b){const e=$(id);if(!e)return;(e.classList.contains('gldot')?[e]:e.querySelectorAll('.gldot')).forEach(g=>{g.dataset.work=a;g.dataset.done=b===undefined?1e9:b;});}
function glDots(t){if(GLD===null)GLD=[...document.querySelectorAll('.gldot')];if(!GLD.length)return;const P=glProg('__dot',$('__dotfs').textContent);
  for(const g of GLD){if(!g.offsetParent)continue;const cv=g.firstElementChild,w=+g.dataset.w;
    glDraw(P,cv,w,w,t,{u_R:+g.dataset.r,u_s:1,u_work:g.dataset.work===undefined?-1:+g.dataset.work,u_done:g.dataset.done===undefined?1e9:+g.dataset.done});}}
function render(t){
  dots(t);
  if(typeof scene==='function')scene(t);
  glDots(t);
  const c=camAt(t), slide=slideAt(t);
  const tx=960-c.s*c.x, ty=540-c.s*c.y;
  $('world').style.transform=`translate(${tx+slide}px,${ty}px) scale(${c.s})`;
  const hd=$('hud'); if(hd) hd.style.transform=`translate(${slide}px,0px)`;
  edge(tx,ty,c.s);
  if(typeof post==='function')post(t);
  window.T_NOW=t;
}
initHUD();
Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>null))]).then(()=>{initEF();render(0);window.READY=true;});
// ---------------------------------------------------------------- năm hình duyệt 04/11 (parts: gia_dinh, danh_dau_loi, dau_dong, cua_cuon, truc)
function giaDinh(pid,t,a){wipe(pid+'_box',t,a,0.45,0);pop(pid+'_l',t,a+0.25);}
function danhDauLoi(pid,t,a){draw(pid+'_v',t,a,0.45);pop(pid+'_i',t,a+0.35);textA(pid+'_ly',t,a+0.45);}
// CEO kiểm chứng: o = {nguoi, nhin, gat, doc (giây đọc, mặc định 1,6), dai (id dải đọc), dau (id dấu tích), cham, day (dây đi tiếp), huong, nhip (nhịp thêm), chop}
function kiemChung(t,o){const doc=o.doc||1.6;if(o.dai)readBand(o.dai,t,o.nhin+0.15,doc);
  if(o.nguoi)act(o.nguoi,t,[['nhin',o.nhin,{dir:o.huong||-1,giu:doc-0.05}],['gat',o.gat]].concat(o.nhip||[]),{blinkFrom:o.chop||0});
  if(o.dau)tickAt(o.dau,t,o.gat+0.25);if(o.day&&o.cham)run(o.cham,o.day,t,o.gat+0.8,0.5);}
const CC_SH=164;   // tấm cửa cao 160 px + 4
function cuaCuonMo(pid,t,a){const s=$(pid+'_s');if(s)s.style.transform=`translateY(${-CC_SH*io(pr(t,a+0.05,0.45))}px)`;}
function cuaCuonKet(pid,t,a){const d=$(pid+'_d');if(d)d.style.opacity=io(pr(t,a+0.1,0.3));const c=$(pid+'_c');if(!c)return;const p=pr(t,a+0.35,0.5);
  c.style.transform=`translateX(${(p>0&&p<1)?2.4*Math.sin(2*Math.PI*3*p)*(1-p):0}px)`;}
function congTen(pid,t,a){const e=$(pid+'_t');if(e)e.style.color=t>=a?TK.ink:TK.ink45;if($(pid+'_tk'))tickAt(pid+'_tk',t,a+0.3);}
function congChu(pid,t,a){textA(pid+'_x',t,a+0.15);textA(pid+'_ly',t,a+0.45);}
// lắc nhẹ của phương án dừng trước cửa kẹt (cộng vào x): 7 px, hai nhịp
function lacDung(t,a){const p=pr(t,a+0.35,0.5);return (p>0&&p<1)?-7*Math.sin(2*Math.PI*2*p)*(1-p):0;}
function trucAt(pid,t,o){run(pid+'_cm',pid+'_ax',t,o.chay,1.0);draw(pid+'_ah',t,o.chay+0.95,0.2);
  const D=o.doan,n=D.length,het=o.het||1e9,G=o.nhom||[];
  const win=g=>{const a=D[g],b=g<n-1?D[g+1]:het;return io(pr(t,a,0.25))*(1-io(pr(t,b,0.25)));};
  for(let g=0;g<n;g++){draw(pid+'_sg'+g,t,D[g],0.45);const l=$(pid+'_lt'+g);if(l)l.style.color=t>=D[g]?TK.ink:TK.ink45;
    (G[g]||[]).forEach(id=>{const r=$(id+'_r');if(r)r.style.opacity=win(g);});}
  for(let g=0;g<G.length;g++){let d=0;for(let h=0;h<n;h++)if(h!==g)d=Math.max(d,win(h));(G[g]||[]).forEach(id=>{const f=$(id+'_f');if(f)f.style.opacity=1-(1-TK.dim)*d;});}
  const ah=$(pid+'_ah');if(ah)ah.style.stroke=t>=D[n-1]+0.4?TK.accent:'';}
