"""C02 · Luồng việc — cảnh ví dụ của kit, dựng lại F34 Bài 2 bằng thành phần dùng chung (AD duyệt 2/11).

Lời đọc: "Ở mức cao nhất, AI nhận một mục tiêu, tự xác định các bước cần làm, dùng công cụ và thực hiện trong phạm vi
được cho phép."
Hình: thẻ mục tiêu → chấm AI → ba thẻ bước tỏa ra rồi gộp → kết quả, khung Phạm vi vẽ quanh khi camera lùi ra.
Ý đồ: AI ở mức hành động làm trọn một việc, nhưng trong phạm vi người cho phép.
Luật chuyển động: mỗi lúc một điểm nhìn (11), thang nhịp (12), biến hình (13), kể bằng trạng thái (14), mỗi lúc một chặng (16),
kết bằng "xong" (17), mép trước mờ (18). Camera lùi ở cuối mà chữ vẫn từ 32 px (s 0,94 × 34 px): từ 04/11 chữ tối thiểu 32 px,
nên chữ các bước rút gọn, chữ trong luồng 34 px, khoảng cách thu lại để lùi ra toàn cảnh vẫn đạt."""
from aichoceo.parts import *
from aichoceo import tokens as T

NAME = 'Luồng việc'
Y = 560
FS = 34                               # chữ trong luồng: lùi camera 0,94 còn 32 px
GOAL_L, GOAL_W = 200, 510
AI_X, TRUNK_X, CARD_L, CARD_W, MERGE_X = 800, 880, 920, 480, 1450
ROWS = [400, 560, 720]
ACT_L, ACT_W = 1500, 360
SCOPE = (160, 296, 1740, 528)          # 40 px quanh luồng; lùi camera s 0,94 thì rộng 1636 px, lề 142
S_PULL = 0.94
STEPS = [('table_chart', 'Lấy số liệu', 'Đã lấy số liệu'),
         ('description', 'Viết tóm tắt', 'Đã viết tóm tắt'),
         ('mail', 'Soạn 12 email', 'Đã soạn 12 email')]


def build(c):
    w = c.word
    T_AI = w('AI nhận') - 0.15
    T_GOAL = w('một mục tiêu')
    T_PAN1 = w('tự xác định') - 0.16
    T_STEP = [round(T_PAN1 + 0.45 + 0.12 * i, 3) for i in range(3)]
    T_TOOL = [round(w('dùng công cụ') + 0.12 * i, 3) for i in range(3)]
    T_DONE = [round(T_TOOL[0] + 0.3 + 0.13 * i, 3) for i in range(3)]
    T_MERGE = T_DONE[2] + 0.19
    T_PAN2 = T_MERGE + 0.17
    T_ACT = w('và thực hiện') + 0.2
    T_PULL = w('trong phạm vi') - 0.01
    r = 32
    paths = {
        'w0': 'M%d %d H%d' % (GOAL_L + GOAL_W + 10, Y, AI_X - 50),
        'w1': 'M%d %d H%d' % (AI_X + 50, Y, TRUNK_X),
        'b0': 'M%d %d V%d Q%d %d %d %d H%d' % (TRUNK_X, Y, ROWS[0] + r, TRUNK_X, ROWS[0], TRUNK_X + r, ROWS[0], CARD_L),
        'b1': 'M%d %d H%d' % (TRUNK_X, Y, CARD_L),
        'b2': 'M%d %d V%d Q%d %d %d %d H%d' % (TRUNK_X, Y, ROWS[2] - r, TRUNK_X, ROWS[2], TRUNK_X + r, ROWS[2], CARD_L),
        'm0': 'M%d %d H%d Q%d %d %d %d V%d' % (CARD_L + CARD_W, ROWS[0], MERGE_X - r, MERGE_X, ROWS[0], MERGE_X, ROWS[0] + r, Y),
        'm1': 'M%d %d H%d' % (CARD_L + CARD_W, Y, MERGE_X),
        'm2': 'M%d %d H%d Q%d %d %d %d V%d' % (CARD_L + CARD_W, ROWS[2], MERGE_X - r, MERGE_X, ROWS[2], MERGE_X, ROWS[2] - r, Y),
        'w2': 'M%d %d H%d' % (MERGE_X, Y, ACT_L),
    }
    body = tag('Ví dụ · Luồng việc')
    body += wires(paths)
    body += scope('scope', *SCOPE, label_size=FS)
    body += P('goal', GOAL_L + GOAL_W / 2, Y, goal_card('Báo cáo doanh số tuần<br>cho 12 cửa hàng', size=FS), z=4)
    body += dot('ai', AI_X, Y, 40, z=5)
    for i, (icon, doing, done) in enumerate(STEPS):
        body += P('c%d' % i, CARD_L + CARD_W / 2, ROWS[i], step_card(i, icon, doing, done, w=CARD_W, size=FS), z=4)
    body += P('act', ACT_L, Y - 42, result_node('r', 'Đã gửi 12 email', ACT_W, size=FS), anchor='TL', z=4)
    for k in range(3):
        body += comet('cm%d' % k)
    js = consts(T_AI=T_AI, T_GOAL=T_GOAL, T_STEP=T_STEP, T_TOOL=T_TOOL, T_DONE=T_DONE, T_MERGE=T_MERGE, T_ACT=T_ACT, T_PULL=T_PULL,
                ACT_W=ACT_W) + RESULT_JS + r"""
function scene(t){
  textA('tag',t,0.7);
  wipe('goal',t,T_GOAL,0.5,24);
  breathe('ai',t,T_AI); run('cm0','w0',t,T_GOAL+0.53,0.3); if(t>T_GOAL+0.6)breathe('ai',t,T_GOAL+0.77);   // chấm AI có sẵn khi cảnh trượt vào, phồng khi nhận việc
  run('cm1','w1',t,T_STEP[0]-0.22,0.18);
  for(let i=0;i<3;i++)draw('b'+i,t,T_STEP[0]-0.12+0.04*i,0.22);
  for(let i=0;i<3;i++){
    wipe('sc'+i,t,T_STEP[i],T_ENTER,20);
    $('sti'+i).style.transform=`scale(${1+0.2*Math.sin(Math.PI*pr(t,T_TOOL[i],0.35))})`;     // icon công cụ phồng 20% (luật 22)
    swapWords('sw'+i,t,T_DONE[i]);
    doneAt('s',i,t,T_DONE[i]);
    $('sac'+i).style.opacity=(t<T_STEP[i]?0:1)*(1-io(pr(t,T_DONE[i]+0.05,0.25)));
  }
  for(let i=0;i<3;i++)draw('m'+i,t,T_MERGE+0.05*i,0.25);
  run('cm2','w2',t,T_MERGE+0.3,0.3);
  pop('act',t,T_ACT-0.2,0.4);
  resultAt('r',t,T_ACT,ACT_W);
  draw('scope',t,T_PULL+0.35,0.75); pop('scopel',t,T_PULL+0.75,0.45);
}"""
    cam = [{'t': 0, 'x': 545, 'y': Y, 's': 1.15},
           {'t': T_PAN1, 'd': 0.85, 'x': 1220, 'y': Y, 's': 1.15, 'e': 'a'},
           {'t': T_PAN2, 'd': 0.80, 'x': 1690, 'y': Y, 's': 1.15, 'e': 'a'},
           {'t': T_PULL, 'd': 0.95, 'x': SCOPE[0] + SCOPE[2] / 2, 'y': Y - 22, 's': S_PULL, 'e': 'a'}]
    # từ điển âm thanh: thẻ mục tiêu vào; AI làm các bước; AI xong. Camera lia, dấu tích của bước (AI tự xong), khung Phạm vi
    # và chữ vào im lặng; mỗi chặng tối đa hai tiếng, cách nhau từ 0,25 giây (tự kiểm TIENG_SAT, TIENG_DAY).
    sfx = [(T_GOAL + 0.05, 'vao_khung'), (T_STEP[0], 'ai_lam_viec'), (T_ACT + 0.08, 'ai_xong')]
    keys = [round(T_GOAL + 0.7, 2), round(T_STEP[2] + 0.6, 2), round(T_DONE[2] + 0.32, 2), round(T_ACT + 0.9, 2), round(c.dur - 0.05, 2)]
    return dict(body=body, js=js, cam=cam, sfx=sfx, keys=keys)
