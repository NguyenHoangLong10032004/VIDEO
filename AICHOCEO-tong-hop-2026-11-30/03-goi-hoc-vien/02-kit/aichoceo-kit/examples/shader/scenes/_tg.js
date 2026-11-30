// chung cho TG_A và TG_B: chấm AI nảy ra ba chấm bước, ba bước bay đi, rồi gom lại sát nhau và nở thành viên thuốc kết quả (luồng việc)
const TG={P0:[160,160],R0:50,KIDS:[[560,50],[560,160],[560,270]],RK:30,M:[960,160],GAP:48,HL:110,RP:44,A1:1.0,A2:2.8,A3:3.6};
function arcP(a,b,p,i){const dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy);if(L<1)return [a[0],a[1]];let nx=-dy/L,ny=dx/L;
  if(ny>0||(ny===0&&i%2)){nx=-nx;ny=-ny;}const c=0.06*L*Math.sin(Math.PI*clamp(p));return [a[0]+dx*p+nx*c,a[1]+dy*p+ny*c];}
function tgAt(t){const S=TG,b=[];
  b.push([S.P0[0],S.P0[1],t<S.A1+0.75?S.R0:Math.max(0,S.R0*(1-spring(t-S.A1-0.75,'nhe')))]);
  S.KIDS.forEach((k,i)=>{const dx=k[0]-S.P0[0],dy=k[1]-S.P0[1],L=Math.hypot(dx,dy),bd=[S.P0[0]+dx/L*(S.R0+S.RK-16),S.P0[1]+dy/L*(S.R0+S.RK-16)];
    const mi=[S.M[0]+(i-1)*S.GAP,S.M[1]],u0=t-S.A1-0.06*i,u1=t-S.A1-0.5-T_STAGGER*i,u2=t-S.A2-0.06*i,u3=t-S.A3;let pos=S.P0,r=0;
    if(u0>0){const q=spring(u0,'nhe');r=S.RK*q;pos=[lerp(S.P0[0],bd[0],q),lerp(S.P0[1],bd[1],q)];}   // nảy ra từ chấm mẹ
    if(u1>0)pos=arcP(bd,k,spring(u1,'gon'),i);                                                           // bay tới chỗ của bước
    if(u2>0)pos=arcP(k,mi,spring(u2,'gon'),i);                                                           // gom lại sát nhau
    if(u3>0)r=S.RK*Math.max(0,1-spring(u3-0.15,'nhe'));
    b.push([pos[0],pos[1],Math.max(0,r)]);});
  const u3=t-S.A3,q=u3>0?spring(u3,'gon'):0;
  return {b,pill:u3>0?[S.M[0],S.M[1],S.HL*q,S.RK+(S.RP-S.RK)*q]:[0,0,0,0]};}
