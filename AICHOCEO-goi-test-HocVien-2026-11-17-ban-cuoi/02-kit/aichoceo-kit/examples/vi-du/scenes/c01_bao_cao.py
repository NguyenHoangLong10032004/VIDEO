"""C01 · Báo cáo tuần — cảnh ví dụ của kit.

Lời đọc: "Mỗi tuần, anh chị nhận một báo cáo doanh số của mười hai cửa hàng. Câu hỏi là: việc này có nên giao cho AI?"
Hình: thẻ báo cáo (thứ của doanh nghiệp, viền màu nhấn) với số liệu thật; chấm AI xuất hiện khi giọng đọc tới "AI";
câu hỏi hiện từng chữ theo giọng (chữ kiểu B) trong thẻ câu chốt.
Ý đồ: đặt tình huống doanh nghiệp và câu hỏi quyết định (executive learning: tình huống → khung → câu hỏi CEO).
Thành phần: TieuDeNhom, The (thẻ chính), ChamAI, CauChot, ChuHien A/B."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Báo cáo tuần'
ROWS = [('Tổng doanh số', '4,2 tỷ'), ('So với tuần trước', '+8%'), ('Cửa hàng dẫn đầu', 'Quận 3')]


def build(c):
    T_CARD = c.word('báo cáo doanh số')
    T_ROWS = c.word('mười hai cửa hàng')
    T_Q = c.words_at('việc này có nên giao cho AI')
    T_AI = T_Q[-1]
    rows = ''.join(('<div id="r%d" style="display: flex; justify-content: space-between; gap: 40px; font-size: 32px; font-weight: 600; opacity: 0">'
                    '<span style="color: %s">%s</span><span>%s</span></div>') % (i, T.INK70, a, b) for i, (a, b) in enumerate(ROWS))
    head = ('<div style="display: flex; align-items: center; gap: 20px; margin-bottom: 30px">%s<div><div style="font-size: 32px; font-weight: 600; color: %s">'
            'Mỗi tuần · 12 cửa hàng</div><div style="font-size: 36px; font-weight: 700">Báo cáo doanh số</div></div></div>') % (ico('table_chart', 72, 'accent'), T.INK45)
    report = card(head + '<div style="display: flex; flex-direction: column; gap: 18px">%s</div>' % rows, 640, main=True, pad='40px 46px 44px')
    body = title(1, 'Giao việc cho ' + hl('AI', 'hlai'))
    body += P('bc', 820, 500, report, z=4)
    body += dot('ai', 1340, 500, 60, z=5)
    qh, nq = words_b('q', 'Việc này có nên giao cho AI?')
    body += closing(qh)
    js = consts(T_CARD=T_CARD, T_ROWS=T_ROWS, T_Q=T_Q, T_AI=T_AI, NQ=nq) + r"""
function scene(t){
  textA('title',t,0.75);
  wipe('bc',t,T_CARD);
  for(let i=0;i<3;i++)vin('r'+i,t,T_ROWS+i*T_STAGGER*2,T_ENTER,14);
  pop('chot',t,T_Q[0]-0.25);
  textB('q',NQ,t,T_Q);
  pop('ai',t,T_AI-0.05); breathe('ai',t,T_AI+0.3);
  highlight('hlai',t,T_AI);
}"""
    cam = [{'t': 0, 'x': 960, 'y': 540, 's': 1}]
    sfx = [(T_CARD, 'vao_khung')]          # từ điển âm thanh: chỉ thẻ chính có tiếng; chấm AI hiện ra, chữ, câu hỏi vào im lặng
    return dict(body=body, js=js, cam=cam, sfx=sfx, keys=[round(T_ROWS + 0.8, 2), round(c.dur - 0.05, 2)])
