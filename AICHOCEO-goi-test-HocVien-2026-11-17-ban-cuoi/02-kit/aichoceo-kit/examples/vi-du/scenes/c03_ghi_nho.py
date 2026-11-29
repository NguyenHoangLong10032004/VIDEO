"""C03 · Câu hỏi cần nhớ — cảnh ví dụ của kit.

Lời đọc: "Trước khi giao, hãy tự hỏi: AI nên được phép làm đến đâu?"
Hình: thẻ ghi nhớ vào trước, dải "Ghi nhớ" rơi ra từ mép trên như gài kẹp, icon dấu hỏi bật lên khi câu hỏi bắt đầu,
câu hỏi hiện từng chữ theo giọng (kiểu B); chữ "đến đâu" được làm nổi khi giọng đọc tới. Dừng ở khung đã xong.
Ý đồ: câu hỏi CEO tự áp vào công ty mình (phần cuối của mạch executive learning).
Thành phần: TheGhiNho, ChuHien B, làm nổi chữ."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Câu hỏi cần nhớ'


def build(c):
    T_Q = c.words_at('AI nên được phép làm đến đâu')
    T_HL = T_Q[-2]
    qh = ' '.join('<span id="q%d" style="display: inline-block; opacity: 0">%s</span>' % (i, w) for i, w in enumerate(['AI', 'nên', 'được', 'phép', 'làm']))
    qh += ' <span id="q5" style="display: inline-block; opacity: 0">%s</span>' % hl('đến đâu?', 'hl')
    q = '<div style="%s; font-size: 60px; line-height: 1.2; white-space: nowrap">%s</div>' % (T.DISPLAY, qh)
    body = P('memo', 960, 520, memo_card('m1', memo_q('m1', q), width=1240), z=4)
    body += P('sub', 960, 780, label('Câu hỏi để anh chị áp vào công ty mình', 32, T.INK70, 500), z=4)
    nb = 6
    times = T_Q[:5] + [T_Q[5]]
    js = consts(T_Q=times, T_HL=T_HL, NQ=nb, T_IN=0.35, T_SUB=round(T_Q[-1] + 0.6, 3)) + r"""
function scene(t){
  vin('memo',t,T_IN,T_ENTER,30);
  memoTab('m1',t,T_IN+0.3);
  memoQ('m1',t,T_Q[0]-0.2);
  textB('q',NQ,t,T_Q);
  highlight('hl',t,T_HL+0.1);
  textA('sub',t,T_SUB);
}"""
    sfx = [(0.65, 'vao_khung')]           # thẻ ghi nhớ là thẻ chính; dấu hỏi, chữ và chữ làm nổi vào im lặng
    return dict(body=body, js=js, cam=[{'t': 0, 'x': 960, 'y': 540, 's': 1}], sfx=sfx, keys=[round(T_Q[2] + 0.2, 2), round(c.dur - 0.05, 2)])
