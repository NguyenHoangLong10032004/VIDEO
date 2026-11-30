"""Tự kiểm bằng máy trước mỗi lô duyệt (đo trong trang, ở các mốc 'keys' của cảnh và cuối cảnh).

Chặn      chữ cần đọc nhỏ hơn body-min (32 px từ 04/11; 11 pt khi xoay ngang trên điện thoại nhỏ) sau khi nhân hệ số camera;
          chữ chính (data-chinh: câu chốt, Ghi nhớ, tiêu đề nhóm, bong bóng suy nghĩ, tên phần) nhỏ hơn key-min (54 px: đọc được
          khi xem dọc); icon mang thông tin nhỏ hơn icon-min (48 px, ICON_NHO) và icon chính (data-icon-chinh: dấu hỏi cạnh câu
          cần nhớ, icon là vật chính của khung) nhỏ hơn icon-key-min (88 px, ICON_CHINH_NHO); chữ bị mép khung cắt;
          chữ đè chữ; chữ đè đường nối hay viền khung; chữ bị thẻ, chip hay ảnh khác che; mặt người bị che;
          đầu người bị mép khung cắt lúc camera đứng yên; ảnh không tải được; lỗi JS;
          chữ tràn ra ngoài thẻ, chip hay ô chứa nó (CHU_TRAN_THE, 0.7.2: thẻ phải co theo chữ, AD 9/11).
Phụ đề    film.json "phu_de": "cc" thì chữ trong dải 950–1040 px (phụ đề một dòng) là Nên sửa, "cung" thì Chặn; chưa khai báo thì không kiểm.
Nên sửa   chữ hoặc khối nằm ngoài lề (140 px hai bên, vùng 100–940 px theo chiều dọc), không tính lúc camera đang đi;
          thẻ hay ô có chữ bị khối khác chồng lên từ 12%; tâm thị giác của cụm chính lệch quá 240 px (luật bố cục 4;
          không đo ở cảnh có ảnh môi trường kín khung);
          đầu người bị mép khung cắt lúc camera đang đi;
          khung chưa đứng yên
          trong 1 giây cuối; cụm chữ không tìm thấy trong lời đọc (đang dùng mốc ước lượng).
Gợi ý     cảnh chưa khai báo 'keys' (mốc để chụp và kiểm); cụm chính dưới 8 cột và dưới 4 hàng (luật bố cục 5);
          chữ đè chữ, che chữ, che thẻ, che mặt khi một trong hai vật đang chuyển động (bay ngang qua, thoáng qua); chữ hay icon
          dưới ngưỡng cỡ lúc đang phóng to hay chạy vào khung (đo lại lúc đứng yên); khối bị mép khung cắt nên engine làm mờ nó đi (đúng khi camera
          đã đi sang chặng khác, sai nếu khối đó đang cần được thấy).

Cố ý tràn (đám chip "quá nhiều công cụ", CEO đứng trên đường đất bị cắt ở mép dưới): thêm data-tran="1" vào phần tử.
Chữ cố ý nằm trên viền (nhãn khung Phạm vi): data-onstroke="1".
Cố ý xếp chồng (đống thẻ, xấp giấy, vật che như mặt bàn trước người): data-che="1" trên nhóm đó; bộ kiểm che khuất bỏ qua nhóm này.
Người: ảnh trong assets/characters tự được nhận; ảnh người khác (ảnh cắt nền, chân dung tạo bằng AI) thêm data-nguoi="<tên>".
Nền tràn khung không tính vào bố cục; nền nhỏ hơn (tường phòng, mặt bàn) thêm data-nen="1" nếu không muốn tính.
Icon: svg của bộ icon mang data-icon (icons.svg tự gắn). Icon chính: data-icon-chinh="1" trên icon hay khối bọc nó. Icon trang trí trong
ô đã có chữ nói cùng điều (ghim trong dải Ghi nhớ): data-ky-hieu="1", không tính cỡ. Icon mờ lùi (dưới 50%) không tính.
Quét chuyển động (0.6.0, mặc định bật; --nhanh để bỏ): ngoài các mốc, đo mỗi 3 khung (8 lần một giây), không tính lúc cảnh đang
trượt vào hay ra. Lỗi kéo dài từ 0,25 giây thì báo Nên sửa, kèm khoảng thời gian: QUET_CHU_CAT (chữ đang thấy rõ bị mép khung cắt),
QUET_NGUOI_CAT (đầu người bị mép khung cắt), QUET_CHE (chữ bị khối khác che từ 30%), QUET_HINH_CAT (hình trên rig lưới chạm mép canvas,
tức đang bị cắt). Lỗi thoáng qua dưới 0,25 giây không báo; riêng che thì tính theo từng chỗ trên chữ và cần liền 0,4 giây, nên thẻ
lướt ngang qua chữ không bị báo. Lỗi đã báo ở mốc (mức Chặn hoặc Nên sửa) thì không báo lại.
Âm thanh (0.7.1): tên tiếng không có trong từ điển âm thanh (tieng.py) là Chặn (TIENG_LA); tên tạm cũ pop, tick, whoosh, low, chime là
Nên sửa (TIENG_CU); hai tiếng cách nhau dưới 0,25 giây là Nên sửa (TIENG_SAT); ba tiếng trong 1,5 giây là Gợi ý (TIENG_DAY).
Hình đứng và camera (0.7.2, dung.py; chỉ khi check có --mp4, và tự chạy sau lệnh film): hình đứng liền từ 4 giây trong lúc có lời là
Nên sửa (DUNG_LAU, luật 23; trừ khung đọc khai báo "doc"); cảnh trên 8 giây không có cú camera là Gợi ý (CAMERA, luật 24).
Kết luận: Đạt (không lỗi) · Sửa rồi giao (có lỗi Chặn hoặc Nên sửa) · Làm lại (từ 3 lỗi Chặn)."""
import io, json, os
import numpy as np
from . import FPS
from . import tokens as T
from . import render as R

CHECK_JS = r"""
(function(o){
  const out=[], texts=[];
  const vis=e=>{let k=1;for(let n=e;n&&n.nodeType===1;n=n.parentElement){const cs=getComputedStyle(n);if(cs.display==='none'||cs.visibility==='hidden')return 0;k*=+cs.opacity;if(n.id==='st')break;}return k;};
  const visIn=(a,stop)=>{let k=1;for(let n=a;n&&n!==stop&&n.nodeType===1;n=n.parentElement){const cs=getComputedStyle(n);if(cs.display==='none'||cs.visibility==='hidden')return 0;k*=+cs.opacity;}return k;};
  const scaleOf=e=>{let s=1;for(let n=e;n&&n.nodeType===1;n=n.parentElement){const tr=getComputedStyle(n).transform;if(tr&&tr!=='none'){const m=new DOMMatrix(tr);s*=Math.hypot(m.a,m.b);}if(n.id==='st')break;}return s;};
  const clipBy=(e,r)=>{let [x0,y0,x1,y1]=r;for(let n=e.parentElement;n&&n.id!=='st';n=n.parentElement){const cs=getComputedStyle(n);
      if(cs.overflowX!=='visible'||cs.overflowY!=='visible'){const q=n.getBoundingClientRect();x0=Math.max(x0,q.left);y0=Math.max(y0,q.top);x1=Math.min(x1,q.right);y1=Math.min(y1,q.bottom);}}
    return [x0,y0,x1,y1];};
  const R=a=>a.map(v=>Math.round(v));
  // camera hay cú trượt đang chạy: luật bố cục đo lúc khung đứng yên, nên bỏ qua kiểm lề
  let moving=false;if(typeof camAt==='function'&&typeof T_NOW!=='undefined'){const a=camAt(T_NOW),b=camAt(T_NOW+1/24);
    moving=Math.abs(a.x-b.x)+Math.abs(a.y-b.y)>0.5||Math.abs(a.s-b.s)>0.0005||Math.abs(slideAt(T_NOW))>0.5;}
  document.querySelectorAll('#st *').forEach(e=>{
    if(e.closest('svg')||e.id==='kitgrid')return;
    let own='',x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
    for(const n of e.childNodes){if(n.nodeType===3&&n.textContent.trim()){own+=n.textContent;const rg=document.createRange();rg.selectNodeContents(n);
      for(const q of rg.getClientRects()){if(q.width*q.height>0){x0=Math.min(x0,q.left);y0=Math.min(y0,q.top);x1=Math.max(x1,q.right);y1=Math.max(y1,q.bottom);}}}}
    own=own.trim();if(!own||x1<=x0)return;
    const op=vis(e);if(op<0.5)return;
    const r=[x0,y0,x1,y1],c=clipBy(e,r);const area=(r[2]-r[0])*(r[3]-r[1]),vis_a=Math.max(0,c[2]-c[0])*Math.max(0,c[3]-c[1]);
    if(vis_a<0.5*area)return;                                   // chữ đang ở sau mép che (chưa vào hoặc đã ra)
    if(r[2]<=0||r[0]>=1920||r[3]<=0||r[1]>=1080)return;           // ở ngoài khung hẳn
    const px=parseFloat(getComputedStyle(e).fontSize)*scaleOf(e);
    const ch=e.closest('[data-chinh]');
    texts.push({e,txt:own.replace(/\s+/g,' ').slice(0,48),r,px,chinh:!!ch&&ch.dataset.chinh!=='0',cap:!!e.closest('[data-min]'),tran:!!e.closest('[data-tran]'),onstroke:!!e.closest('[data-onstroke]'),hud:!!e.closest('#hud')});
  });
  const pend=[];      // lỗi cỡ, che, đè: xét chuyển động ở cuối rồi mới đẩy ra
  const MV_CO=' · đang phóng to hoặc chạy vào khung, đo lại lúc đứng yên';
  for(const x of texts){
    const min=x.cap?o.minc:o.min;
    if(x.px<min-0.5)pend.push({lv:'Chặn',code:'CHU_NHO',msg:`Chữ "${x.txt}" cỡ ${x.px.toFixed(1)} px, dưới ${min} px (đã tính hệ số camera): dưới 11 pt khi xoay ngang trên điện thoại nhỏ`,r:R(x.r),els:[x.e],mv:MV_CO});
    else if(x.chinh&&x.px<o.key-0.5)pend.push({lv:'Chặn',code:'CHU_CHINH_NHO',msg:`Chữ chính "${x.txt}" cỡ ${x.px.toFixed(1)} px, dưới ${o.key} px: không đọc được khi xem dọc trên điện thoại`,r:R(x.r),els:[x.e],mv:MV_CO});
    if(!x.tran&&(x.r[0]<-1||x.r[2]>1921||x.r[1]<-1||x.r[3]>1081))out.push(['Chặn','CHU_BI_CAT',`Chữ "${x.txt}" bị mép khung cắt`,R(x.r)]);
    else if(!moving&&!x.tran&&(x.r[0]<o.m-1||x.r[2]>1920-o.m+1||x.r[1]<o.top-1||x.r[3]>o.bottom+1))out.push(['Nên sửa','NGOAI_LE',`Chữ "${x.txt}" nằm ngoài lề`,R(x.r)]);
  }
  // icon hai tầng (04/11): mọi icon mang thông tin từ icon-min, icon chính từ icon-key-min; đo bề rộng icon × hệ số camera
  document.querySelectorAll('#st svg[data-icon]').forEach(s=>{
    if(s.closest('[data-ky-hieu]'))return;
    if(vis(s)<0.5)return;
    const b=s.getBoundingClientRect();const r=[b.left,b.top,b.right,b.bottom],c=clipBy(s,r);
    const area=(r[2]-r[0])*(r[3]-r[1]),va=Math.max(0,c[2]-c[0])*Math.max(0,c[3]-c[1]);
    if(area<=0||va<0.5*area)return;
    if(r[2]<=0||r[0]>=1920||r[3]<=0||r[1]>=1080)return;
    const px=parseFloat(s.getAttribute('width'))*scaleOf(s);const nm=s.dataset.icon;
    const kc=s.closest('[data-icon-chinh]');const key=!!kc&&kc.dataset.iconChinh!=='0';
    const dm=s.closest('[data-min]');const min=dm&&+dm.dataset.min?+dm.dataset.min:o.imin;
    if(px<min-0.5)pend.push({lv:'Chặn',code:'ICON_NHO',msg:`Icon "${nm}" cỡ ${px.toFixed(1)} px, dưới ${min} px (đã tính hệ số camera): khó nhận ra khi xoay ngang trên điện thoại nhỏ`,r:R(r),els:[s],mv:MV_CO});
    else if(key&&px<o.ikey-0.5)pend.push({lv:'Chặn',code:'ICON_CHINH_NHO',msg:`Icon chính "${nm}" cỡ ${px.toFixed(1)} px, dưới ${o.ikey} px: không nhận ra khi xem dọc trên điện thoại`,r:R(r),els:[s],mv:MV_CO});
  });
  for(let i=0;i<texts.length;i++)for(let j=i+1;j<texts.length;j++){const a=texts[i],b=texts[j];
    if(a.e.contains(b.e)||b.e.contains(a.e))continue;
    {const ca=a.e.closest('[data-che]'),cb=b.e.closest('[data-che]');if(ca&&cb&&(ca===cb||ca.dataset.che===cb.dataset.che))continue;}   // cùng một đống (cùng giá trị data-che)
    const w=Math.min(a.r[2],b.r[2])-Math.max(a.r[0],b.r[0]),h=Math.min(a.r[3],b.r[3])-Math.max(a.r[1],b.r[1]);
    if(w>4&&h>4)pend.push({lv:'Chặn',code:'CHU_DE_CHU',msg:`Chữ "${a.txt}" đè chữ "${b.txt}"`,r:R([Math.max(a.r[0],b.r[0]),Math.max(a.r[1],b.r[1]),Math.min(a.r[2],b.r[2]),Math.min(a.r[3],b.r[3])]),els:[a.e,b.e]});}
  // đường nối, dây, viền khung vẽ bằng SVG: lấy mẫu dọc nét đã vẽ, xem có điểm nào nằm trong ô chữ
  const strokes=[];
  document.querySelectorAll('#st svg path, #st svg line, #st svg rect, #st svg circle, #st svg polyline').forEach(g=>{
    const cs=getComputedStyle(g);if(cs.stroke==='none'||!cs.stroke||parseFloat(cs.strokeWidth)<=0)return;if(vis(g)<0.5)return;
    if(g.closest('[data-onstroke]'))return;
    const bb=g.getBoundingClientRect();if(Math.hypot(bb.width,bb.height)<60)return;     // bỏ nét trong icon, dấu tích
    let drawn=1;const da=cs.strokeDasharray;if(da&&da!=='none'&&g.getAttribute('pathLength')==='1'){drawn=1-parseFloat(cs.strokeDashoffset||0);}
    if(drawn<=0.01)return;strokes.push([g,drawn]);});
  for(const [g,drawn] of strokes){let L;try{L=g.getTotalLength();}catch(_){continue;}const M=g.getScreenCTM();if(!M)continue;
    const n=Math.max(8,Math.ceil(L*Math.abs(M.a||1)/6));const hits=new Set();
    for(let k=0;k<=n;k++){const u=k/n;if(u>drawn)break;const p=g.getPointAtLength(u*L);const q=new DOMPoint(p.x,p.y).matrixTransform(M);
      for(const x of texts){if(x.onstroke||hits.has(x))continue;if(q.x>x.r[0]+3&&q.x<x.r[2]-3&&q.y>x.r[1]+3&&q.y<x.r[3]-3){hits.add(x);
        out.push(['Chặn','CHU_DE_NET',`Chữ "${x.txt}" đè lên đường nối hoặc viền`,R(x.r)]);}}}}
  // khối (thẻ, chip, ảnh) nằm ngoài lề
  for(const [e,bx,by,bw,bh] of (typeof EF!=='undefined'&&!moving?EF:[])){if(e.querySelector('[data-tran]'))continue;
    {const c=camAt(T_NOW),tx=960-c.s*c.x+slideAt(T_NOW),ty=540-c.s*c.y;const X0=bx*c.s+tx,Y0=by*c.s+ty,X1=X0+bw*c.s,Y1=Y0+bh*c.s;
     const iw=Math.max(0,Math.min(X1,1920)-Math.max(X0,0)),ih=Math.max(0,Math.min(Y1,1080)-Math.max(Y0,0)),fr=(iw*ih)/Math.max(1,(X1-X0)*(Y1-Y0));
     if(fr>0.02&&fr<0.995&&[...e.querySelectorAll('*')].some(c=>!c.children.length&&c.getBoundingClientRect().width>0&&visIn(c,e)>0.3)&&bw*bh<0.75*1920*1080){out.push(['Gợi ý','KHOI_BI_CAT',`Khối "${e.dataset.ef}" bị mép khung cắt (${Math.round(fr*100)}% còn trong khung) nên engine làm mờ nó đi`,R([X0,Y0,X1,Y1])]);continue;}}
    if(vis(e)<0.5)continue;
    let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;e.querySelectorAll('*').forEach(c=>{if(c.closest('.efskip')||c.closest('svg[width="1920"]'))return;if(c.closest('svg')&&c.tagName.toLowerCase()!=='svg')return;
      const q=c.getBoundingClientRect();if(q.width*q.height<=0||vis(c)<0.5)return;
      // chỉ tính thứ thật sự vẽ ra (ảnh, svg, nền, viền, chữ); khung chứa rỗng có nội dung đang ẩn thì không tính (0.3.0)
      {const cs=getComputedStyle(c),tg=c.tagName.toLowerCase();const bg=cs.backgroundColor;const bgA=bg&&bg!=='transparent'&&!/,\s*0\)$/.test(bg);
       const ink=['img','svg','canvas','video'].includes(tg)||(cs.backgroundImage&&cs.backgroundImage!=='none')||bgA||parseFloat(cs.borderTopWidth)>0||parseFloat(cs.borderLeftWidth)>0||[...c.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
       if(!ink)return;}
      const k=clipBy(c,[q.left,q.top,q.right,q.bottom]);if(k[2]<=k[0]||k[3]<=k[1])return;
      x0=Math.min(x0,k[0]);y0=Math.min(y0,k[1]);x1=Math.max(x1,k[2]);y1=Math.max(y1,k[3]);});
    if(x1<=x0)continue;if((x1-x0)*(y1-y0)>0.75*1920*1080)continue;if(x1<=0||x0>=1920||y1<=0||y0>=1080)continue;
    if(x0<o.m-1||x1>1920-o.m+1||y0<o.top-1||y1>o.bottom+1)out.push(['Nên sửa','KHOI_NGOAI_LE',`Khối "${e.dataset.ef}" nằm ngoài lề`,R([x0,y0,x1,y1])]);}
  // ---- 0.2.0: che khuất, người, bố cục, ảnh hỏng ----
  // hit-test cần pointer-events: tạm bật cho cả world (vùng đầu vẫn đứng trên cùng nên không bị che)
  const pe=document.createElement('style');pe.textContent='#world,#world *{pointer-events:auto!important}';document.head.appendChild(pe);
  const alphaOf=c=>{if(!c||c==='transparent')return 0;const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return 1;const p=m[1].split(/[\s,\/]+/).filter(Boolean);return p.length>3?parseFloat(p[3]):1;};
  const SVGSKIP=['svg','g','defs','clippath','mask','lineargradient','radialgradient','stop','text','tspan','pattern','filter'];
  const painted=e=>{if(!e||e.nodeType!==1||e.closest('#kitgrid'))return false;const tag=e.tagName.toLowerCase();
    if(tag==='img'||tag==='canvas'||tag==='video'||tag==='image')return true;
    if(e instanceof SVGElement)return !SVGSKIP.includes(tag);
    const cs=getComputedStyle(e);if(cs.backgroundImage&&cs.backgroundImage!=='none')return true;return alphaOf(cs.backgroundColor)>0.3;};
  const efOf=e=>{const p=e&&e.closest&&e.closest('[data-ef]');return p?p.dataset.ef:(e?e.tagName.toLowerCase():'?');};
  const nameOf=e=>{const t=(e.innerText||e.textContent||'').replace(/\s+/g,' ').trim();return t?`"${t.slice(0,32)}"`:`khối ${efOf(e)}`;};
  // điểm (x,y): null nếu điểm không nằm trên vật; false nếu vật thấy được; phần tử che nếu bị che
const GLC=new Map(),GLB=new Map();
  const isGl=e=>!!e&&e.tagName==='CANVAS'&&!!e.closest('[data-gl],.gldot');
  const glA=(c,x,y)=>{const b=c.getBoundingClientRect();if(!b.width||!b.height)return 0;let g=GLC.get(c);if(!g){g=c.getContext('2d');GLC.set(c,g);}
    const px=Math.floor((x-b.left)/b.width*c.width),py=Math.floor((y-b.top)/b.height*c.height);if(px<0||py<0||px>=c.width||py>=c.height)return 0;return g.getImageData(px,py,1,1).data[3]/255;};
  const glBox=c=>{if(GLB.has(c))return GLB.get(c);const b=c.getBoundingClientRect(),W=c.width,H=c.height,d=c.getContext('2d').getImageData(0,0,W,H).data,st=Math.max(1,Math.floor(Math.min(W,H)/96));
    let x0=1e9,y0=1e9,x1=-1,y1=-1;for(let y=0;y<H;y+=st)for(let x=0;x<W;x+=st)if(d[(y*W+x)*4+3]>60){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}
    let r=null;if(x1>=0){const sx=b.width/W,sy=b.height/H;r={left:b.left+x0*sx,top:b.top+y0*sy,right:b.left+Math.min(W,x1+st)*sx,bottom:b.top+Math.min(H,y1+st)*sy};r.width=r.right-r.left;r.height=r.bottom-r.top;}
    GLB.set(c,r);return r;};
  const boxOf=e=>isGl(e)?glBox(e):e.getBoundingClientRect();
  const coverAt=(x,y,mine)=>{if(x<0||y<0||x>=1920||y>=1080)return null;const st=document.elementsFromPoint(x,y);const i=st.findIndex(mine);if(i<0)return null;
    for(let k=0;k<i;k++){const c=st[k];if(!painted(c)||vis(c)<0.3||c.closest('[data-che]'))continue;if(isGl(c)&&glA(c,x,y)<0.3)continue;return c;}return false;};   // lớp shader: chỉ tính chỗ có hình
  const sample=(r,nx,ny,mine,inset)=>{let inside=0,cov=0;const by=new Map();const ins=inset||0;
    for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const x=r[0]+ins+(r[2]-r[0]-2*ins)*(i+0.5)/nx,y=r[1]+ins+(r[3]-r[1]-2*ins)*(j+0.5)/ny;const c=coverAt(x,y,mine);
      if(c===null)continue;inside++;if(c){cov++;by.set(c,(by.get(c)||0)+1);}}
    let top=null,n=0;for(const [c,k] of by)if(k>n){n=k;top=c;}return {inside,cov,frac:inside?cov/inside:0,top};};
  // 0.7.2: chữ tràn khỏi thẻ (AD 9/11, trang góp ý dc6 00:07.0: "text out ra khỏi box"): thẻ, chip, ô phải co theo chữ.
  // Thẻ = tổ tiên gần nhất có nền (độ đậm từ 30%) hoặc viền từ 2 px. Chữ phải chạm thẻ mới tính (nhãn đặt hẳn dưới nút là chú thích).
  // Ngang: lệch quá 2 px; dọc: quá 20% cỡ chữ (khung chữ cao hơn dòng).
  const boxLook=n=>{const cs=getComputedStyle(n);if(alphaOf(cs.backgroundColor)>0.3)return cs;
    return ['Top','Right','Bottom','Left'].some(k=>parseFloat(cs['border'+k+'Width'])>=2&&alphaOf(cs['border'+k+'Color'])>0.3)?cs:null;};
  for(const x of texts){if(x.tran||x.onstroke)continue;
    let bx=null,bs=null;for(let n=x.e;n&&n.nodeType===1&&n.id!=='st'&&n.id!=='world';n=n.parentElement){if(n instanceof SVGElement)break;const c=boxLook(n);if(c){bx=n;bs=c;break;}}
    if(!bx||bx.closest('[data-tran]'))continue;const q=bx.getBoundingClientRect();if(q.width*q.height>0.45*1920*1080||q.width<8||q.height<8)continue;
    const k=scaleOf(bx),bw=v=>parseFloat(v)*k;
    if(Math.min(x.r[2],q.right)-Math.max(x.r[0],q.left)<=0||Math.min(x.r[3],q.bottom)-Math.max(x.r[1],q.top)<=0)continue;   // chú thích đặt hẳn ngoài thẻ (nhãn dưới nút): không phải tràn
    const dx=Math.max(q.left+bw(bs.borderLeftWidth)-x.r[0],x.r[2]-(q.right-bw(bs.borderRightWidth)));
    const dy=Math.max(q.top+bw(bs.borderTopWidth)-x.r[1],x.r[3]-(q.bottom-bw(bs.borderBottomWidth)))-0.2*x.px;
    if(dx>2||dy>0)pend.push({lv:'Chặn',code:'CHU_TRAN_THE',msg:`Chữ "${x.txt}" tràn ra ngoài thẻ chứa nó ${Math.round(Math.max(dx,dy+0.2*x.px))} px: thẻ phải co theo chữ (luật brand 9/11)`,
      r:R(x.r),els:[x.e,bx],mv:' · thẻ hoặc chữ đang đổi cỡ, đo lại lúc đứng yên'});}
  // 1. chữ bị khối khác che (khác "chữ đè chữ": thẻ, chip, ảnh nằm trên chữ)
  // gộp theo vật che: một dòng cho mỗi vật che, kể tên những thứ bị che
  // vật đang bay ngang qua (đổi chỗ giữa hai khung liền nhau) thì che thoáng qua là chuyện của chuyển động: hạ xuống Gợi ý
  const group=(code,lv,verb)=>{const m=new Map();return {add:(cov,what,r,f,tgt)=>{if(!m.has(cov))m.set(cov,[]);m.get(cov).push([what,r,f,tgt]);},
    flush:()=>{for(const [cov,list] of m){const u=[Math.min(...list.map(i=>i[1][0])),Math.min(...list.map(i=>i[1][1])),Math.max(...list.map(i=>i[1][2])),Math.max(...list.map(i=>i[1][3]))];
      const names=list.map(i=>i[0]),fmax=Math.max(...list.map(i=>i[2]));
      pend.push({lv,code,msg:`${nameOf(cov)} ${verb} ${names.length>1?names.length+' chỗ: ':''}${names.slice(0,6).join(', ')}${names.length>6?'…':''} (tới ${Math.round(fmax*100)}%)`,r:R(u),els:[cov,...list.map(i=>i[3])]});}}};};
  const g1=group('CHU_BI_CHE','Chặn','che chữ');
  for(const x of texts){if(x.tran||x.hud||x.e.closest('[data-che]'))continue;
    const q=sample([x.r[0]+2,x.r[1]+2,x.r[2]-2,x.r[3]-2],6,3,el=>el===x.e||x.e.contains(el));
    if(q.inside>=6&&q.frac>=0.2)g1.add(q.top,`"${x.txt}"`,x.r,q.frac,x.e);}
  g1.flush();
  // 2. thẻ, ô có chữ bị khối khác chồng lên (chip đè ô lịch, thẻ đè thẻ). Cố ý xếp chồng: data-che="1" trên nhóm đó
  const blocks=[...document.querySelectorAll('#world *')].filter(e=>{if(e instanceof SVGElement||['img','canvas','video'].includes(e.tagName.toLowerCase()))return false;
    if(!painted(e)||e.closest('[data-che]')||e.closest('[data-tran]'))return false;const b=e.getBoundingClientRect();if(b.width<40||b.height<40||b.width*b.height>0.45*1920*1080)return false;
    if(vis(e)<0.5)return false;return texts.some(x=>e.contains(x.e));});
  const g2=group('KHOI_BI_CHE','Nên sửa','chồng lên thẻ hoặc ô có chữ');
  for(const b of blocks){const q0=b.getBoundingClientRect();const q=sample([q0.left,q0.top,q0.right,q0.bottom],8,5,el=>el===b||b.contains(el),3);
    if(q.inside>=10&&q.frac>=0.12&&q.top&&!q.top.contains(b))g2.add(q.top,nameOf(b),[q0.left,q0.top,q0.right,q0.bottom],q.frac,b);}
  g2.flush();
  // 3. người: mặt bị che, đầu bị mép khung cắt. Người = ảnh trong assets/characters hoặc phần tử có data-nguoi
  const ppl=new Set();document.querySelectorAll('#world [data-nguoi], #world img[src*="/characters/"]').forEach(e=>ppl.add(e));
  document.querySelectorAll('#world svg image').forEach(i=>{const h=i.getAttribute('href')||i.getAttribute('xlink:href')||'';if(h.includes('/characters/')){const s=i.closest('svg');if(s)ppl.add(s);}});
  for(const p of ppl){if(vis(p)<0.5)continue;const b=p.getBoundingClientRect();if(b.width<30||b.height<30)continue;const w=b.width,h=b.height,nm=p.dataset.nguoi&&p.dataset.nguoi!=='1'&&p.dataset.nguoi!=='tran'?'"'+p.dataset.nguoi+'"':('trong khối '+efOf(p));
    const face=[b.left+0.25*w,b.top+0.12*h,b.right-0.25*w,b.top+0.48*h];
    const q=sample(face,5,4,el=>el===p||p.contains(el));
    if(q.inside>=6&&q.frac>=0.3)pend.push({lv:'Chặn',code:'MAT_BI_CHE',msg:`Mặt người ${nm} bị ${nameOf(q.top)} che ${Math.round(q.frac*100)}%`,r:R(face),els:[q.top,p]});
    const ht=(window.__DAU||{})[(p.tagName==='IMG'?p.getAttribute('src'):((p.querySelector&&p.querySelector('img'))||{}).getAttribute?.('src'))||'']||0;const head=[b.left+0.2*w,b.top+ht*h,b.right-0.2*w,b.top+0.5*h];const ia=Math.max(0,Math.min(head[2],1920)-Math.max(head[0],0))*Math.max(0,Math.min(head[3],1080)-Math.max(head[1],0));
    const ha=(head[2]-head[0])*(head[3]-head[1]);const fr=ha>0?ia/ha:1;const anc=p.parentElement&&p.parentElement.closest('[data-tran]');
    if(!anc&&p.dataset.nguoi!=='tran'&&fr>0&&fr<0.98)out.push([moving?'Nên sửa':'Chặn','NGUOI_BI_CAT',`Đầu người ${nm} bị mép khung cắt (còn ${Math.round(fr*100)}% trong khung)`,R(head)]);}
  if(pend.length&&typeof render==='function'&&typeof T_NOW!=='undefined'){const t0=T_NOW;const all=[...new Set(pend.flatMap(f=>f.els))];
    const at=()=>new Map(all.map(e=>{const b=e.getBoundingClientRect();return [e,[b.left,b.top,b.width,b.height]];}));
    const a=at();render(t0+1/24);const b=at();render(t0);
    for(const f of pend){const mv=f.els.some(e=>{const p=a.get(e),q=b.get(e);return Math.abs(p[0]-q[0])+Math.abs(p[1]-q[1])+Math.abs(p[2]-q[2])+Math.abs(p[3]-q[3])>1.5;});
      out.push(mv?['Gợi ý',f.code,f.msg+(f.mv||' · vật đang chuyển động, che thoáng qua'),f.r]:[f.lv,f.code,f.msg,f.r]);}}
  else for(const f of pend)out.push([f.lv,f.code,f.msg,f.r]);
  // dải phụ đề (film.json phu_de): gộp theo khối
  if(o.pd){const m=new Map();for(const x of texts){if(x.hud||!(x.r[3]>o.pd[0]&&x.r[1]<o.pd[1]))continue;const k=efOf(x.e);if(!m.has(k))m.set(k,[]);m.get(k).push(x);}
    for(const [k,l] of m){const u=[Math.min(...l.map(x=>x.r[0])),Math.min(...l.map(x=>x.r[1])),Math.max(...l.map(x=>x.r[2])),Math.max(...l.map(x=>x.r[3]))];
      out.push([o.pd[2],'VUNG_PHU_DE',`Chữ trong khối "${k}" (${l.map(x=>x.txt).join(' ').slice(0,40)}) nằm trong dải phụ đề ${o.pd[0]}–${o.pd[1]} px`,R(u)]);}}
  // 4. ảnh không tải được
  document.querySelectorAll('#st img').forEach(i=>{if(i.complete&&i.naturalWidth===0&&vis(i)>0.3){const b=i.getBoundingClientRect();out.push(['Chặn','ANH_HONG',`Ảnh không tải được: ${(i.getAttribute('src')||'').split('/').pop()}`,R([b.left,b.top,b.right,b.bottom])]);}});
  // 5. bố cục (luật bố cục 4, 5): tâm thị giác của cụm chính và cỡ cụm, đo lúc camera đứng yên
  // cảnh môi trường (ảnh hay mảng nền kín khung, như hệ hình C): ảnh nền mang sức nặng thị giác nên không đo tâm cụm
  const envShot=[...document.querySelectorAll('#world img, #world canvas, #world video')].some(i=>{const q=boxOf(i);if(!q)return false;
    const iw=Math.max(0,Math.min(q.right,1920)-Math.max(q.left,0)),ih=Math.max(0,Math.min(q.bottom,1080)-Math.max(q.top,0));return vis(i)>0.5&&iw*ih>=0.75*1920*1080;});
  if(!moving&&!envShot){let A=0,cx=0,cy=0,u=[1e9,1e9,-1e9,-1e9];
    document.querySelectorAll('#world *').forEach(e=>{if(!painted(e)||vis(e)<0.3||e.closest('[data-nen]')||e.closest('#kitgrid'))return;
      for(let n=e.parentElement;n&&n.id!=='world';n=n.parentElement)if(painted(n))return;          // chỉ lấy khối ngoài cùng
      const b=boxOf(e);if(!b)return;const x0=Math.max(0,b.left),y0=Math.max(0,b.top),x1=Math.min(1920,b.right),y1=Math.min(1080,b.bottom);if(x1<=x0||y1<=y0)return;
      const a=(x1-x0)*(y1-y0);if(a<200||(b.width*b.height)>0.45*1920*1080)return;                 // bỏ nền tràn khung
      A+=a;cx+=a*(x0+x1)/2;cy+=a*(y0+y1)/2;u=[Math.min(u[0],x0),Math.min(u[1],y0),Math.max(u[2],x1),Math.max(u[3],y1)];});
    if(A>0){cx/=A;cy/=A;
      if(Math.abs(cx-960)>240||Math.abs(cy-540)>240)out.push(['Nên sửa','LECH_TAM',`Tâm thị giác của cụm chính ở (${Math.round(cx)}, ${Math.round(cy)}), lệch khỏi tâm khung quá 240 px (luật bố cục 4)`,R([cx-30,cy-30,cx+30,cy+30])]);
      if(u[2]-u[0]<1080&&u[3]-u[1]<520)out.push(['Gợi ý','CUM_NHO',`Cụm chính chỉ ${Math.round(u[2]-u[0])} × ${Math.round(u[3]-u[1])} px, dưới 8 cột hoặc 4 hàng (luật bố cục 5)`,R(u)]);}}
  pe.remove();
  return out;
})(OPTS)
"""

SCAN_JS = r"""
(function(){
  if(typeof slideAt==='function'&&typeof T_NOW!=='undefined'&&Math.abs(slideAt(T_NOW))>0.5)return [];
  const out=[], R=a=>a.map(v=>Math.round(v));
  const vis=e=>{let k=1;for(let n=e;n&&n.nodeType===1;n=n.parentElement){const cs=getComputedStyle(n);if(cs.display==='none'||cs.visibility==='hidden')return 0;k*=+cs.opacity;if(n.id==='st')break;}return k;};
  const pe=document.createElement('style');pe.textContent='#world,#world *{pointer-events:auto!important}';document.head.appendChild(pe);
  const glA=(c,x,y)=>{const b=c.getBoundingClientRect();if(!b.width||!b.height)return 0;const px=Math.floor((x-b.left)/b.width*c.width),py=Math.floor((y-b.top)/b.height*c.height);
    if(px<0||py<0||px>=c.width||py>=c.height)return 0;return c.getContext('2d').getImageData(px,py,1,1).data[3]/255;};
  const clipBy=(e,r)=>{let [x0,y0,x1,y1]=r;for(let n=e.parentElement;n&&n.id!=='st';n=n.parentElement){const cs=getComputedStyle(n);
      if(cs.overflowX!=='visible'||cs.overflowY!=='visible'){const q=n.getBoundingClientRect();x0=Math.max(x0,q.left);y0=Math.max(y0,q.top);x1=Math.min(x1,q.right);y1=Math.min(y1,q.bottom);}}
    return [x0,y0,x1,y1];};
  const texts=[];
  document.querySelectorAll('#st *').forEach(e=>{if(e.closest('svg')||e.id==='kitgrid')return;let own='',x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
    for(const n of e.childNodes){if(n.nodeType===3&&n.textContent.trim()){own+=n.textContent;const rg=document.createRange();rg.selectNodeContents(n);
      for(const q of rg.getClientRects()){if(q.width*q.height>0){x0=Math.min(x0,q.left);y0=Math.min(y0,q.top);x1=Math.max(x1,q.right);y1=Math.max(y1,q.bottom);}}}}
    own=own.trim();if(!own||x1<=x0)return;if(vis(e)<0.6)return;if(e.closest('[data-tran]'))return;
    const r=[x0,y0,x1,y1],c=clipBy(e,r);if(Math.max(0,c[2]-c[0])*Math.max(0,c[3]-c[1])<0.5*(x1-x0)*(y1-y0))return;   // chữ đang ở sau mép che của chính nó (lật số, chữ trồi lên)
    texts.push({e,txt:own.replace(/\s+/g,' ').slice(0,40),r:c});});
  for(const x of texts){const [a,b,c,d]=x.r,w=c-a,h=d-b;const iw=Math.max(0,Math.min(c,1920)-Math.max(a,0)),ih=Math.max(0,Math.min(d,1080)-Math.max(b,0));const f=iw*ih/(w*h);
    if(f>0.15&&f<0.97)out.push(['QUET_CHU_CAT',x.txt,`Chữ "${x.txt}" bị mép khung cắt (còn ${Math.round(f*100)}%)`,R(x.r)]);
    else if(f>=0.97){let pi=0;for(const fx of [0.2,0.5,0.8])for(const fy of [0.35,0.65]){pi++;const px=a+w*fx,py=b+h*fy;if(px<0||py<0||px>1919||py>1079)continue;
        const top=document.elementsFromPoint(px,py).find(el=>{if(el.id==='st'||el.id==='world'||el.id==='hud')return false;const cs=getComputedStyle(el);
          const painted=(cs.backgroundColor&&cs.backgroundColor!=='rgba(0, 0, 0, 0)')||el.tagName==='IMG'||(el.tagName==='CANVAS'&&(!el.closest('[data-gl],.gldot')||glA(el,px,py)>0.3))||el.tagName==='image'||(el.tagName!=='svg'&&el.closest('svg')&&el.tagName!=='g');return painted||el===x.e||x.e.contains(el);});
        if(top&&top!==x.e&&!x.e.contains(top)&&!top.contains(x.e)&&!top.closest('[data-che]')&&vis(top)>0.4)out.push(['QUET_CHE',x.txt+'#'+pi,`Chữ "${x.txt}" bị khối khác che`,R(x.r)]);}}}
  const ppl=new Set();document.querySelectorAll('#world [data-nguoi], #world img[src*="/characters/"]').forEach(e=>{if(e.dataset.nguoi!=='tran')ppl.add(e);});
  document.querySelectorAll('#world svg image').forEach(i=>{const h=i.getAttribute('href')||i.getAttribute('xlink:href')||'';if(h.includes('/characters/')){const s=i.closest('svg');if(s)ppl.add(s);}});
  for(const p of ppl){if(vis(p)<0.5||(p.parentElement&&p.parentElement.closest('[data-tran]')))continue;const b=p.getBoundingClientRect();if(b.width<30||b.height<30)continue;
    const ht=(window.__DAU||{})[(p.tagName==='IMG'?p.getAttribute('src'):((p.querySelector&&p.querySelector('img'))||{}).getAttribute?.('src'))||'']||0;const head=[b.left+0.2*b.width,b.top+ht*b.height,b.right-0.2*b.width,b.top+0.5*b.height];const ia=Math.max(0,Math.min(head[2],1920)-Math.max(head[0],0))*Math.max(0,Math.min(head[3],1080)-Math.max(head[1],0));
    const fr=ia/((head[2]-head[0])*(head[3]-head[1]));const nm=p.dataset.nguoi&&p.dataset.nguoi!=='1'?p.dataset.nguoi:'người';if(fr>0&&fr<0.98)out.push(['QUET_NGUOI_CAT',nm,`Đầu người "${nm}" bị mép khung cắt (còn ${Math.round(fr*100)}%)`,R(head)]);}
  // rig lưới: hình chạm mép trên, trái, phải của canvas là đang bị cắt (mép dưới là chân, cố ý)
  document.querySelectorAll('#world canvas[id$="_cv"]').forEach(cv=>{if(vis(cv)<0.5)return;const W=cv.width,H=cv.height,c2=document.createElement('canvas');c2.width=W;c2.height=H;
    const g=c2.getContext('2d');g.drawImage(cv,0,0);const top=g.getImageData(0,0,W,2).data,lf=g.getImageData(0,0,2,H-8).data,rt=g.getImageData(W-2,0,2,H-8).data;
    const any=a=>{for(let i=3;i<a.length;i+=4)if(a[i]>24)return true;return false;};
    if(any(top)||any(lf)||any(rt)){const b=cv.getBoundingClientRect();const nm=(cv.id||'').replace(/_cv$/,'');out.push(['QUET_HINH_CAT',nm,`Hình "${nm}" chạm mép canvas của rig lưới: đang bị cắt (tăng pad hoặc giảm biên độ)`,R([b.left,b.top,b.right,b.bottom])]);}});
  pe.remove();return out;})()
"""

CHAM_JS = r"""[...document.querySelectorAll('.gldot canvas, #world svg')].filter(e=>e.tagName==='CANVAS'||e.querySelector('g.blob')).map(e=>{const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom];})"""

GRID_JS = r"""
(function(){const st=document.getElementById('st');const d=document.createElement('div');d.id='kitgrid';
d.style.cssText='position:absolute;left:0;top:0;width:1920px;height:1080px;z-index:999;pointer-events:none';
let s='<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">';
const m=140,g=40,cw=(1920-2*m-11*g)/12;
for(let i=0;i<12;i++)s+=`<rect x="${m+i*(cw+g)}" y="0" width="${cw}" height="1080" fill="rgba(255,61,90,0.06)"/>`;
s+=`<rect x="${m}" y="100" width="${1920-2*m}" height="840" fill="none" stroke="rgba(255,61,90,0.8)" stroke-width="2"/>`;
for(const [y,c] of [[200,'rgba(9,13,25,.35)'],[220,'rgba(9,13,25,.35)'],[860,'rgba(9,13,25,.35)'],[880,'rgba(9,13,25,.35)']])s+=`<path d="M${m} ${y} H${1920-m}" stroke="${c}" stroke-width="2" stroke-dasharray="8 8"/>`;
for(const x of [733,1187])s+=`<path d="M${x} 0 V1080" stroke="rgba(128,64,255,.75)" stroke-width="2" stroke-dasharray="12 8"/>`;
for(const y of [413,667])s+=`<path d="M0 ${y} H1920" stroke="rgba(128,64,255,.75)" stroke-width="2" stroke-dasharray="12 8"/>`;
for(const x of [733,1187])for(const y of [413,667])s+=`<circle cx="${x}" cy="${y}" r="9" fill="rgba(128,64,255,.9)"/>`;
s+='<text x="146" y="96" font-size="20" fill="rgba(255,61,90,.9)" font-family="sans-serif">lề 140 · vùng đầu 100–200 · sân khấu 220–860 · chốt 880–940 · tỉ lệ vàng</text></svg>';
d.innerHTML=s;st.appendChild(d);})()
"""


# Dải phụ đề (luật xem trên điện thoại, chốt 4/11: CC bật tắt được, một dòng): film.json "phu_de": "cc" (bật tắt được, Nên sửa) | "cung" (in cứng, Chặn) | "khong".
PHU_DE = (950, 1040)   # phụ đề CC một dòng (AD chốt 4/11); trước: 860–1040 cho hai dòng


def opts(phu_de=None):
    L, S = T.LAYOUT, T.SPACE
    pd = [PHU_DE[0], PHU_DE[1], 'Chặn' if phu_de == 'cung' else 'Nên sửa'] if phu_de in ('cc', 'cung') else None
    return {'m': S['frame-margin'], 'top': L['zone-head-top'], 'bottom': L['zone-closing-bottom'], 'min': T.size('body-min'), 'minc': T.size('caption-icon'),
            'key': T.size('key-min'), 'imin': T.ICON_MIN, 'ikey': T.ICON_KEY_MIN, 'pd': pd}


def _img(raw):
    from PIL import Image
    return np.asarray(Image.open(io.BytesIO(raw)).convert('RGB'), dtype=np.int16)


def check_tieng(sfx):
    """Từ điển âm thanh (chốt 04/11): tên phải có trong tieng.BANK; tên tạm cũ (pop, tick, whoosh, low, chime) báo để đổi;
    hai tiếng cách nhau ít nhất 0,25 giây; mỗi chặng tối đa hai tiếng (đo trong 1,5 giây)."""
    from . import tieng
    out = []
    evs = sorted([e for e in sfx if isinstance(e[1], str)], key=lambda e: e[0])
    for e in evs:
        if e[1] in tieng.CU:
            out.append(('Nên sửa', 'TIENG_CU', e[0], 'Tiếng tạm "%s" ở %.2f s: đổi sang tên trong từ điển âm thanh (đang phát thành "%s"); chữ, nhãn, '
                        'dấu tích tổng kết thì bỏ tiếng' % (e[1], e[0], tieng.CU[e[1]]), None))
        elif e[1] not in tieng.BANK:
            out.append(('Chặn', 'TIENG_LA', e[0], 'Tiếng "%s" không có trong từ điển âm thanh (%s)' % (e[1], ', '.join(tieng.BANK)), None))
    for a, c in zip(evs, evs[1:]):
        if c[0] - a[0] < 0.25:
            out.append(('Nên sửa', 'TIENG_SAT', c[0], 'Hai tiếng "%s" và "%s" cách nhau %.2f s (tối thiểu 0,25 s)' % (a[1], c[1], c[0] - a[0]), None))
    for i in range(len(evs) - 2):
        if evs[i + 2][0] - evs[i][0] < 1.5:
            out.append(('Gợi ý', 'TIENG_DAY', evs[i][0], 'Ba tiếng trong %.2f s (từ %.2f s): mỗi chặng tối đa hai tiếng' % (evs[i + 2][0] - evs[i][0], evs[i][0]), None))
            break
    return out


def check_scene(f, r, shots_dir, scan=True):
    """Kiểm một cảnh; trả danh sách lỗi [(mức, mã, lúc, mô tả, ô)]."""
    from PIL import Image, ImageDraw
    issues = []
    try:
        html, b, c = f.build(r, film_mode=False)
    except Exception as e:
        return [('Chặn', 'LOI_DUNG', 0.0, 'Không dựng được cảnh: %s' % e, None)], {}
    hp = f.html_path(r, html, 'kiem')
    times = sorted(set([round(t, 2) for t in b['keys'] if 0 <= t <= r['dur']] + [round(r['dur'] - 0.05, 2)]))
    if not b['keys']:
        issues.append(('Gợi ý', 'CHUA_CO_MOC', 0.0, 'Cảnh chưa khai báo keys (mốc chụp và kiểm); đang kiểm ở cuối cảnh', None))
    for p in c.missing:
        issues.append(('Nên sửa', 'THIEU_CHU', 0.0, 'Không thấy "%s" trong lời đọc: chuyển động đang dùng mốc ước lượng' % p, None))
    for ev in b.get('sfx', []):
        if not (0 <= ev[0] <= r['dur']):
            issues.append(('Nên sửa', 'SFX_NGOAI', ev[0], 'Hiệu ứng âm thanh ở %.2f s nằm ngoài cảnh (0–%.2f s)' % (ev[0], r['dur']), None))
    issues += check_tieng(b.get('sfx', []))
    try:
        s = R.Shooter(hp)
    except Exception as e:
        return issues + [('Chặn', 'LOI_JS', 0.0, str(e), None)], b
    try:
        s.set(0.0)
        dau_nguoi(s)
        o = json.dumps(opts(f.cfg.get('phu_de')))
        for t in times:
            s.set(t)
            got = s.eval(CHECK_JS.replace('OPTS', o))
            seen = set()
            mine = []
            for lv, code, msg, rect in got:
                if (code, msg) in seen:
                    continue
                seen.add((code, msg))
                mine.append((lv, code, t, msg, rect))
            if mine:
                os.makedirs(shots_dir, exist_ok=True)
                im = Image.open(io.BytesIO(s.pg.screenshot(type='png'))).convert('RGB')
                dr = ImageDraw.Draw(im)
                for lv, code, tt, msg, rect in mine:
                    if rect:
                        dr.rectangle([rect[0] - 4, rect[1] - 4, rect[2] + 4, rect[3] + 4], outline=(255, 40, 60) if lv == 'Chặn' else (255, 160, 0), width=5)
                im.save(os.path.join(shots_dir, '%s_%05.2f.png' % (r['id'], t)))
            issues += mine
        # dừng cuối: khung phải đứng yên ít nhất 1 giây (t-hold-end); chấm AI thở được phép
        hold = T.TIME['t-hold-end']
        if r['dur'] > hold + 0.2:
            a, z = _img(s.jpeg(r['dur'] - hold)), _img(s.jpeg(r['dur'] - 0.04))
            dif = np.abs(a - z).max(axis=2) > 24
            # chấm AI được phép động lúc đứng yên (vệt sáng trôi, thở): bỏ vùng của chấm
            for x0, y0, x1, y1 in s.eval(CHAM_JS):
                dif[max(0, int(y0)):max(0, int(y1)), max(0, int(x0)):max(0, int(x1))] = False
            ch = dif.mean()
            if ch > 0.015:
                issues.append(('Nên sửa', 'CHUA_DUNG', r['dur'] - hold, 'Khung chưa đứng yên trong %.1f giây cuối (%.1f%% điểm ảnh còn đổi)' % (hold, ch * 100), None))
    except Exception as e:
        issues.append(('Chặn', 'LOI_JS', 0.0, str(e), None))
    finally:
        s.close()
    # quét chuyển động giữa các mốc (mặc định bật): lỗi kéo dài từ 0,25 giây
    if scan:
        try:
            issues += scan_scene(f, r, hp, issues, shots_dir)
        except Exception as e:
            issues.append(('Gợi ý', 'QUET_LOI', 0.0, 'Không quét được chuyển động: %s' % e, None))
    # cùng một lỗi ở nhiều mốc: giữ mốc đầu
    out, seen = [], set()
    for it in issues:
        k = (it[1], it[3])
        if k not in seen:
            seen.add(k)
            out.append(it)
    return out, b


QUET_FAM = {'QUET_CHU_CAT': ('CHU_BI_CAT',), 'QUET_NGUOI_CAT': ('NGUOI_BI_CAT',), 'QUET_CHE': ('CHU_BI_CHE', 'CHU_DE_CHU'), 'QUET_HINH_CAT': ()}


DAU_JS = r"""
(function(){const out=new Set();document.querySelectorAll('#world [data-nguoi], #world img[src*="/characters/"]').forEach(p=>{
  const i=p.tagName==='IMG'?p:p.querySelector('img');if(i&&i.getAttribute('src'))out.add(i.getAttribute('src'));});return [...out];})()
"""

DAU_DO_JS = r"""
async (m)=>{const res={};for(const [src,data] of Object.entries(m)){try{const im=new Image();im.src=data;await im.decode();
  const W=64,H=Math.max(8,Math.round(64*im.naturalHeight/Math.max(1,im.naturalWidth)));const c=document.createElement('canvas');c.width=W;c.height=H;
  const g=c.getContext('2d');g.drawImage(im,0,0,W,H);const d=g.getImageData(0,0,W,H).data;let top=0;
  outer:for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(d[(y*W+x)*4+3]>40){top=y;break outer;}res[src]=Math.max(0,top/H-0.01);}catch(e){}}
  window.__DAU=res;return res;}
"""


def dau_nguoi(s):
    """Đỉnh đầu thật của mỗi ảnh người (bỏ phần trong suốt phía trên tóc), để luật "đầu bị mép khung cắt" đo đúng tóc chứ không đo khoảng trống."""
    import base64, urllib.parse
    m = {}
    for src in s.eval(DAU_JS):
        if src.startswith('data:'):
            m[src] = src
            continue
        p = urllib.parse.unquote(src[7:]) if src.startswith('file://') else None
        if p and os.path.exists(p):
            mime = 'image/svg+xml' if p.endswith('.svg') else ('image/png' if p.endswith('.png') else 'image/jpeg')
            m[src] = 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())
    return s.pg.evaluate(DAU_DO_JS, m) if m else {}


QUET_MIN = {'QUET_CHE': 0.4}   # che: một chỗ trên chữ bị che liền 0,4 giây; thẻ lướt qua che mỗi chỗ rất ngắn


def scan_scene(f, r, hp, key_issues, shots_dir, step=3, min_dur=0.25):
    """Đo mỗi `step` khung giữa các mốc; gộp các lần liền nhau của cùng một lỗi trên cùng một vật thành khoảng thời gian."""
    from PIL import Image, ImageDraw
    dt = step / FPS
    seen = {}            # (mã, vật) → [(t, mô tả, ô)…]
    s = R.Shooter(hp)
    try:
        s.set(0.0)
        dau_nguoi(s)
        t = 0.0
        while t < r['dur'] - 0.02:
            s.set(t)
            for code, subj, msg, rect in s.eval(SCAN_JS):
                seen.setdefault((code, subj), []).append((round(t, 3), msg, rect))
            t += dt
        out = []
        for (code, subj), hits in seen.items():
            base = subj.split('#')[0] if code == 'QUET_CHE' else subj
            # đã báo ở mốc cho cùng vật thì thôi
            fam = QUET_FAM.get(code, ())
            if any(i[0] != 'Gợi ý' and i[1] in fam and base and base[:20] in i[3] for i in key_issues):
                continue
            runs, cur = [], [hits[0]]
            for h in hits[1:]:
                if h[0] - cur[-1][0] <= dt * 1.5:
                    cur.append(h)
                else:
                    runs.append(cur); cur = [h]
            runs.append(cur)
            for run in runs:
                dur = run[-1][0] - run[0][0] + dt
                if dur < QUET_MIN.get(code, min_dur):
                    continue
                mid = run[len(run) // 2]
                out.append(('Nên sửa', code, run[0][0], '%s · từ %.2f tới %.2f s' % (mid[1], run[0][0], run[-1][0] + dt), mid[2], mid[0], base))
        # che: nhiều điểm của cùng một dòng chữ → giữ khoảng dài nhất trong các khoảng chồng nhau
        keep = []
        for o in sorted(out, key=lambda o: -(float(o[3].rsplit('tới ', 1)[1][:-2]) - o[2])):
            if o[1] == 'QUET_CHE' and any(k[1] == 'QUET_CHE' and k[6] == o[6] and k[2] <= o[5] <= float(k[3].rsplit('tới ', 1)[1][:-2]) for k in keep):
                continue
            keep.append(o)
        out = sorted(keep, key=lambda o: o[2])
        # ảnh đánh dấu ở giữa mỗi khoảng
        for lv, code, t0, msg, rect, tm, _ in out:
            if not rect:
                continue
            s.set(tm)
            os.makedirs(shots_dir, exist_ok=True)
            im = Image.open(io.BytesIO(s.pg.screenshot(type='png'))).convert('RGB')
            ImageDraw.Draw(im).rectangle([rect[0] - 4, rect[1] - 4, rect[2] + 4, rect[3] + 4], outline=(255, 160, 0), width=5)
            im.save(os.path.join(shots_dir, '%s_quet_%05.2f.png' % (r['id'], tm)))
        return [o[:5] for o in out]
    finally:
        s.close()


def verdict(issues):
    nb = sum(1 for i in issues if i[0] == 'Chặn')
    ns = sum(1 for i in issues if i[0] == 'Nên sửa')
    v = 'Làm lại' if nb >= 3 else ('Sửa rồi giao' if (nb or ns) else 'Đạt')
    return v, nb, ns


def run_film(f, ids=None, scan=True, mp4=None):
    shots = os.path.join(f.out, 'check')
    allr, lines = {}, []
    dg = {}
    if mp4:                                    # 0.7.2: hình đứng và camera đo trên phim đã dựng (dung.py, luật 23, 24)
        from . import dung as DG
        dg, dl = DG.measure(f, mp4, ids)
        print('\n'.join(dl))
    for r in f.rows:
        if ids and r['id'] not in ids:
            continue
        iss, b = check_scene(f, r, shots, scan)
        iss = iss + dg.get(r['id'], [])
        allr[r['id']] = iss
        v, nb, ns = verdict(iss)
        lines.append('%s · %s · %s (Chặn %d, Nên sửa %d)' % (r['id'], b.get('name', '') if isinstance(b, dict) else '', v, nb, ns))
        order = {'Chặn': 0, 'Nên sửa': 1, 'Gợi ý': 2}
        for lv, code, t, msg, rect in sorted(iss, key=lambda i: (order[i[0]], i[2])):
            lines.append('  [%s] %s · %.2f s · %s' % (lv, code, t, msg))
    flat = [i for v in allr.values() for i in v]
    v, nb, ns = verdict(flat)
    head = 'Tự kiểm %s: %s · Chặn %d · Nên sửa %d' % (f.name, v, nb, ns)
    text = head + '\n' + '\n'.join(lines) + '\n'
    if nb or ns:
        text += 'Ảnh đánh dấu lỗi: %s\n' % shots
    os.makedirs(shots, exist_ok=True)
    open(os.path.join(shots, 'bao-cao.txt'), 'w', encoding='utf-8').write(text)
    json.dump({k: [list(i) for i in v] for k, v in allr.items()}, open(os.path.join(shots, 'bao-cao.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(text)
    return 1 if nb else 0
