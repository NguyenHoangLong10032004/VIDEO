"""Lớp shader WebGL2 dùng chung (kit 0.7.0; AD chọn 04/11: chấm AI và tách gộp bằng shader). Mỗi lớp là một canvas tô bằng một fragment shader, vẽ lại mỗi khung
theo t nên vẫn tất định như mọi chuyển động khác của kit (render(t) chụp ở khung nào cũng ra đúng một hình).

gl_layer(u, w, h, body, tex=None): đặt bằng P(...) như mọi thành phần. body là GLSL có hàm vec4 shade(vec2 p): p tính bằng px
từ góc trên trái của lớp, trả màu thường (chưa nhân alpha). Có sẵn: u_t (giây), u_size (w, h), u_px (điểm ảnh máy trên 1 px),
u_tex (ảnh tex), màu C_PRIMARY, C_LIGHT, C_TINT, C_INK, C_CARD, C_LINE, C_GROUND, C_ACCENT, và các hàm hash11, hash12, vnoise, fbm, rot,
smin (gộp mềm), cover (phủ của hình theo khoảng cách, khử răng cưa), eo, prog, over.
JS trong scene(t): shade(u, t, {u_ten: số | [x, y…] | [[x, y, r]…]}).

Mọi lớp vẽ chung một ngữ cảnh WebGL2 rồi chép sang canvas 2D của lớp (engine.js), nên một cảnh có bao nhiêu chấm AI cũng được.
Hiệu ứng: chấm AI (dot_svg / dot trong parts.py dùng DOT_FS, JS dotWork cho hạt), goo_gl (tách và gộp mềm, giữ nét 3 px),
mascot_px (mascot hiện ra dạng điểm ảnh, bản thử; glow đang làm riêng)."""
import base64, io, os
from . import tokens as T
def _character(name):
    from .parts import character
    return character(name)


def _v3(hex_):
    h = hex_.lstrip('#')
    return '%.4f, %.4f, %.4f' % tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def prelude():
    cols = dict(PRIMARY=T.PRIMARY, LIGHT=T.PRIMARY_LIGHT, TINT=T.PRIMARY_TINT, INK=T.INK, CARD=T.CARD, LINE=T.LINE, GROUND=T.GROUND, ACCENT=T.ACCENT)
    consts = ''.join('const vec3 C_%s = vec3(%s);\n' % (k, _v3(v)) for k, v in cols.items())
    return ('#version 300 es\nprecision highp float;\nuniform vec2 u_size;\nuniform float u_t;\nuniform float u_px;\nuniform sampler2D u_tex;\nout vec4 o_;\n'
            + consts + r"""
float hash11(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
float hash12(vec2 p){vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
float vnoise(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);
  return mix(mix(hash12(i),hash12(i+vec2(1,0)),u.x),mix(hash12(i+vec2(0,1)),hash12(i+vec2(1,1)),u.x),u.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vnoise(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return s;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}   // quay theo chiều kim đồng hồ trên màn hình (y hướng xuống), như rotate() của SVG
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float cover(float d){return clamp(.5-d*u_px,0.,1.);}
float eo(float x){x=clamp(x,0.,1.);return 1.-pow(1.-x,3.);}
float prog(float t,float a,float d){return clamp((t-a)/max(d,1e-6),0.,1.);}
vec4 over(vec4 a,vec4 b){float o=a.a+b.a*(1.-a.a);return vec4((a.rgb*a.a+b.rgb*b.a*(1.-a.a))/max(o,1e-5),o);}
vec4 shade(vec2 p);
void main(){vec2 p=vec2(gl_FragCoord.x,u_size.y*u_px-gl_FragCoord.y)/u_px;vec4 c=shade(p);o_=vec4(c.rgb*c.a,c.a);}
""")


def _data_uri(path, max_w=None):
    if max_w:
        from PIL import Image
        im = Image.open(path).convert('RGBA')
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, 'PNG')
        return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
    mime = 'image/svg+xml' if path.endswith('.svg') else 'image/png'
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


def gl_layer(u, w, h, body, tex=None, scale=2, tex_w=None, attrs=''):
    """Lớp shader w × h px (canvas u_sh, mã u_fs, ảnh u_tx). Ảnh nhúng thẳng vào trang (data URI) để WebGL đọc được."""
    tx = ''
    if tex:
        tx = '<img id="%s_tx" src="%s" alt="" style="position: absolute; width: 1px; height: 1px; opacity: 0">' % (u, _data_uri(tex, tex_w))
    return ('<div data-gl="%s"%s style="position: relative; width: %gpx; height: %gpx">%s'
            '<canvas id="%s_sh" width="%d" height="%d" data-w="%g" data-h="%g" style="position: absolute; left: 0; top: 0; width: %gpx; height: %gpx; pointer-events: none"></canvas>'
            '<script type="x-shader/x-fragment" id="%s_fs">%s</script></div>') % (
        u, attrs, w, h, tx, u, round(w * scale), round(h * scale), w, h, w, h, u, prelude() + body)


# ---------------------------------------------------------------- 1. chấm AI: dòng chảy và hạt (dot_gl ở cuối file; parts.dot_svg gọi)
DOT_FS = r"""
uniform float u_R;     // bán kính chấm (px)
uniform float u_s;     // thở, phồng (1 = cỡ gốc)
uniform float u_work;  // lúc bắt đầu làm việc: hạt bay ra (âm: không có hạt)
uniform float u_done;  // lúc xong: hạt chậm dần rồi tan
const int NP=14;
vec4 shade(vec2 p){
  vec2 q=(p-u_size*.5)/u_s; float R=u_R, r=length(q), t=u_t;
  // ba vệt sáng như bản SVG (quay 8, 12, 10 giây một vòng), thêm dòng nhiễu cuộn chậm cho mềm như chất lỏng
  vec2 w=q/R;
  vec2 wp=w+.38*(vec2(fbm(w*1.25+vec2(.10*t,-.07*t)),fbm(w*1.25+vec2(-.08*t,.11*t)+4.7))-.5);
  vec2 b1=rot(6.2832*t/8.)*vec2(-.413,-.253), b2=rot(-6.2832*t/12.)*vec2(.467,.227), b3=rot(6.2832*t/10.)*vec2(-.04,.56);
  vec3 col=C_PRIMARY;
  col=mix(col,C_LIGHT,.75*clamp(1.-length(wp-b1)/.787,0.,1.));
  col=mix(col,C_LIGHT,.60*clamp(1.-length(wp-b2)/.72,0.,1.));
  col=mix(col,C_LIGHT,.50*clamp(1.-length(wp-b3)/.613,0.,1.));
  vec4 dotc=vec4(col,cover((r-R)*u_s));
  if(u_work<0.)return dotc;
  // hạt: trong chấm là vệt sáng mềm, nhòe; ra khỏi mép chấm thành màu đặc xanh chính, mép sắc
  float D=.7, te=t;
  if(t>u_done){float x=prog(t,u_done,D);te=u_done+D*(1.-pow(1.-x,3.))/3.;}
  float fade=1.-prog(t,u_done,D);
  float ga=0.; vec4 outc=vec4(0.);
  for(int i=0;i<NP;i++){
    float fi=float(i), s=hash11(fi*1.37+.21), P=1.5+.9*s, off=s*P*.8;
    float tau=te-u_work-off; if(tau<0.)continue;
    float k=floor(tau/P), t0=u_work+off+k*P;
    if(t0>u_done)continue;
    float age=(te-t0)/P; if(age>=1.)continue;
    float sg=hash11(fi*5.1+k*1.3)>.5?1.:-1.;
    float ang=6.2832*hash11(fi*7.3+k*3.1)+1.1*age*sg;
    float rr=R*(.18+1.6*eo(age));
    vec2 pp=vec2(sin(ang),-cos(ang))*rr;
    float rp=max(2.5,(4.+4.*hash11(fi*2.9+k))*R/150.);
    float dist=length(q-pp);
    float life=(1.-smoothstep(.72,1.,age))*fade;
    float ins=1.-smoothstep(R-rp,R+rp,rr);
    float sgm=rp*1.7; ga=max(ga,ins*life*.85*exp(-dist*dist/(2.*sgm*sgm)));
    float cv=cover((dist-rp*mix(.55,1.,life))*u_s)*(1.-ins)*life;
    outc=over(vec4(C_PRIMARY,cv),outc);
  }
  dotc.rgb=mix(dotc.rgb,C_LIGHT,ga*dotc.a);
  return over(outc,dotc);
}
"""


# ---------------------------------------------------------------- 2. mascot hiện ra dạng điểm ảnh (luật 4)
PX_FS = r"""
uniform float u_a;   // lúc bắt đầu hiện
uniform float u_d;   // thời lượng
vec4 shade(vec2 p){
  vec2 uv=p/u_size; float x=prog(u_t,u_a,u_d);
  if(x<=0.)return vec4(0.);
  if(x>=1.){vec4 c=texture(u_tex,uv);return vec4(c.rgb/max(c.a,1e-4),c.a);}
  // ô vuông thu dần theo bậc 40 → 24 → 14 → 9 → 5 → 3 → 2 px: mỗi bậc giữ vài khung, ra cảm giác điểm ảnh kỹ thuật số
  float lv=floor(eo(x)*7.), cs=max(2.,floor(40.*pow(.6,lv)+.5));
  vec2 cell=floor(p/cs), cc=(cell+.5)*cs;
  float lod=log2(max(1.,cs*float(textureSize(u_tex,0).x)/u_size.x));
  vec4 c=textureLod(u_tex,cc/u_size,lod); float a=step(.45,c.a); vec3 rgb=c.rgb/max(c.a,1e-4);
  // thứ tự hiện: từ dưới lên, xen ngẫu nhiên theo ô; ô mới hiện lóe xanh sáng rồi về màu thật
  float order=.6*(1.-cc.y/u_size.y)+.4*hash12(cell*1.7+cs);
  float age=x*1.35-order; if(age<0.)return vec4(0.);
  rgb=mix(rgb,C_LIGHT,.9*(1.-smoothstep(0.,.22,age)));
  return vec4(rgb,a);
}
"""


def mascot_px(u, pose='hero-t', w=420):
    """Mascot hiện ra dạng điểm ảnh (luật 4, cách thứ hai). JS: shade(u, t, {u_a: lúc, u_d: 0.75}). Ảnh lấy từ assets/characters."""
    return gl_layer(u, w, w, PX_FS, tex=_character('mascot-%s.png' % pose), tex_w=w * 2)


# ---------------------------------------------------------------- 3. tách và gộp mềm (giữ nét 3 px)
GOO_FS = r"""
uniform vec3 u_b[4];   // tối đa bốn chấm: x, y, bán kính (bán kính 0 thì bỏ)
uniform vec4 u_pill;   // viên thuốc: tâm x, y, nửa đoạn thẳng, bán kính (bán kính 0 thì bỏ)
uniform float u_k;     // độ gộp mềm (px): 0 là gộp cứng
uniform float u_mode;  // 0 tô kín xanh chính; 1 ruột trắng, viền 3 px mực 14%
vec4 shade(vec2 p){
  float d=1e5;
  for(int i=0;i<4;i++){vec3 b=u_b[i];if(b.z>0.)d=smin(d,length(p-b.xy)-b.z,max(u_k,1e-3));}
  if(u_pill.w>0.){vec2 q=p-u_pill.xy;q.x=max(abs(q.x)-u_pill.z,0.);d=smin(d,length(q)-u_pill.w,max(u_k,1e-3));}
  float a=cover(d);
  if(u_mode<.5)return vec4(C_PRIMARY,a);
  float st=cover(abs(d+1.5)-1.5);
  return vec4(mix(C_CARD,C_LINE,st),a);
}
"""


def goo_gl(u, w, h, mode=0):
    """Tách và gộp mềm trên một lớp w × h. JS: shade(u, t, {u_b: [[x, y, r]×4], u_pill: [x, y, nửa, r], u_k: 44, u_mode}); mẫu dàn nhịp: examples/shader/scenes/tg_tach_gop.py."""
    return gl_layer(u, w, h, GOO_FS)


def dot_script():
    """Mã shader của chấm AI, chèn một lần vào trang (page.py tự chèn khi trang có .gldot)."""
    return '<script type="x-shader/x-fragment" id="__dotfs">%s</script>' % (prelude() + DOT_FS)


def dot_gl(r, room=1.9):
    """Chấm AI bằng shader, chiếm đúng ô 2r × 2r như bản SVG; canvas rộng hơn (room) để hạt bay ra ngoài mép."""
    w = round(2 * r * room)
    off = (2 * r - w) / 2
    return ('<span class="gldot" data-cham="1" data-r="%g" data-w="%d" style="position: relative; display: block; width: %dpx; height: %dpx">'
            '<canvas width="%d" height="%d" style="position: absolute; left: %gpx; top: %gpx; width: %dpx; height: %dpx; pointer-events: none"></canvas></span>') % (
        r, w, 2 * r, 2 * r, w * 2, w * 2, off, off, w, w)
