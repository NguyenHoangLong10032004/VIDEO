"""Sinh mascot-spec-for-ai.txt (spec + prompt từng ảnh + khối chấm) và mascot-spec.json.
Nội dung khớp doc "Mascot AI cho CEO · Guideline tạo hình bằng AI". python3 viet_spec.py <thư mục ra>"""
import json, os, sys

out = sys.argv[1]

SPEC = '''CHARACTER SPEC — "AI cho CEO" mascot. Follow this spec for every image in this chat.

REFERENCE
Image 1 (mascot-master.png) is the canonical character. Match it exactly: shapes, proportions, colors, material, lighting. When this text and Image 1 disagree, Image 1 wins. Image 2 (character sheet) shows the same character with measurements and colors. Never redesign, restyle or "improve" the character.

IDENTITY (all must be present in every image, nothing more)
1. Light bulb: one round yellow sphere on top. A perfect ball, never a flattened dome.
2. Antenna: one short, straight, blue tube joining the bulb to the top of the helmet. Exactly one antenna.
3. Head: a round glossy blue helmet, slightly wider than tall. The front is a large white oval face visor framed by a thick blue rim. A small round ear cap bulges on each side.
4. Eyes: two tall vertical navy pill shapes, each with one small white highlight near the top. The face has NO mouth, no nose, no eyebrows, no cheeks.
5. Body: a small blue egg shape, clearly smaller than the head. A white U-shaped bib on the chest carries one upright, bold, blue letter "S". Under the body is a white half-dome. No legs, no wheels, no feet.
6. Arms: a yellow ball shoulder joint, then a very short blue tube, then a large white C-shaped crab claw with a blue inner side. No elbows, no hands, no fingers.

PROPORTIONS (height measured from the top of the bulb to the bottom of the white dome)
- Bulb plus antenna: about 18% of the height. Head: about 45%. Body including the dome: about 37%.
- The head is about 1.5 times wider than the body.
- The bulb diameter is about one quarter of the head width. Each shoulder ball is about the same size as the bulb.
- Each claw is about as tall as the body.
- The blue arm tube is never longer than one shoulder-ball diameter, even when reaching.
- Total height is about 2.2 head heights. Chunky, compact, toy-like.

COLORS
- Blue helmet, body, antenna, arm tubes: #1871FE, shading down to #0A57DB, highlights #4F95F2.
- White visor, bib, claws, dome: #EEF2FA, shading #C0D1F1. A cool, slightly blue white, never cream or grey.
- Yellow bulb and shoulder balls: #F8B42F, highlight #FEE371. Bulb rays: #FDAF07.
- Navy eyes: #1B3C8D.
- Area balance: about 55% white, 33% blue, 7% yellow, 4% navy.

MATERIAL AND LIGHT
- Soft, smooth, matte-glossy plastic toy. 3D render. Every edge is rounded. Very thin panel seams on the helmet.
- Soft studio key light from the top-left, one clear specular highlight on the helmet and on the bulb, a subtle rim light on the right.
- No metal, no LEDs, no screens, no scratches, no surface texture, no black outlines, no flat 2D cartoon look.

VIEW AND STAGING
- Default camera: eye level, three-quarter view turned slightly to the right of the image.
- The character always floats in the air. It never stands on the ground. A soft pale-blue elliptical shadow sits on the ground below it, with a clear gap.
- Plain pure white background. No scenery, no floor line, no props unless the prompt names them.
- Full body in frame, centered, with a generous empty margin on every side. Nothing is cropped: not the bulb rays, not the claw tips.

FACE STATES (use only these)
- normal: two tall navy pills, highlight at the top-left.
- happy: two thick navy arcs curving downward like "^ ^".
- surprised: pills about 15% larger and rounder.
- thinking: pills shifted to the upper corner of the visor, looking up toward the bulb.
- worried: pills slightly lower, their top edges cut on a slant toward the middle, like drooping lids.

BULB STATES (use only these)
- off: pale yellow, no rays.
- on: warm yellow with 4 short rays, 2 on each side, angled upward.
- bright: glowing yellow with 4 longer rays and a soft glow around the bulb.

PROPS
Only the props a prompt names: a white clipboard, a navy pen, a white task card. Props are plain, rounded, toy-like, with no text and no logos. Props are held low, below the bib, in front of the white dome, so the "S" stays fully visible. A prop is small: about as wide as the body. A held prop is clearly gripped: its edge sits inside the open C of a claw, one claw tip in front of the prop and one behind it. A prop never floats in front of the claws.

NEVER
- Never add a mouth, eyebrows, legs, hands, fingers, elbows, clothing, hats, glasses or accessories.
- Never add text, numbers or logos other than the single upright "S". Never slant, change or remove the "S".
- Never cover any part of the "S" with a claw, a prop or anything else. The whole "S" is always visible.
- Never flatten the bulb, never change the number of rays, never add a second antenna.
- Never mirror or flip the image: the "S" would read backwards. A pose facing the other way is drawn fresh.
- Never place the character on a blue background or in a scene.

BEFORE OUTPUT, CHECK
Count: 1 bulb, 1 antenna, 2 eyes, 0 mouth, 2 yellow shoulder balls, 2 white C-claws, 1 upright and fully visible "S", 0 legs. Compare with Image 1: same head-to-body ratio, same colors, same plastic finish. Nothing touches the image edge. If any check fails, fix it before showing the image.'''

HEAD = ('Image 1 is the canonical character. Image 2 is its character sheet. Image 3 is the pose sketch: '
        'copy its pose, not its drawing style. Follow the CHARACTER SPEC.\nDraw the character from Image 1, unchanged.\n')
TAIL = ('Full body, centered, generous white margin, nothing cropped, floating with a soft pale-blue shadow below. '
        'Plain pure white background. Square 1:1.')
B = {'off': 'off, pale yellow, no rays.', 'on': 'on, 4 short rays.', 'bright': 'bright, glowing, 4 longer rays and a soft glow.'}

T1 = '''Image 1 is the canonical character. Image 2 is its character sheet. Follow the CHARACTER SPEC.
Create a character turnaround of the character in Image 1, unchanged.
Layout: four full-body views in one horizontal row, left to right: (1) front, (2) three-quarter view turned to the right, (3) right side profile, (4) back. Same size, same height, all floating at the same level with the same soft pale-blue shadow below each.
Back view: plain blue back of the helmet with thin panel seams, plain blue back of the body with no bib and no letter, bulb and antenna visible, claws seen from behind.
Side view: the visor is seen edge-on, one eye visible, one claw in front of the body.
Face: normal. Bulb: on, 4 short rays.
Plain pure white background, even spacing, generous margin, nothing cropped. No labels, no text, no grid. Wide 16:9.'''

T2 = '''Image 1 is the canonical character. Image 2 is its character sheet. Follow the CHARACTER SPEC.
Create an expression sheet: five close-ups of the head and bulb of the character in Image 1, unchanged, all at the same three-quarter angle as Image 1, in one horizontal row, same size.
(1) normal eyes, bulb on. (2) happy eyes, bulb on. (3) surprised eyes, bulb bright. (4) thinking eyes looking up at the bulb, bulb off. (5) worried eyes, bulb off.
The face never has a mouth, nose or eyebrows: only the eyes change.
Plain pure white background, even spacing, nothing cropped. No labels, no text. Wide 16:9.'''

# mã, tên, việc, pose, extra, face, bulb, prop, tail (None = mặc định)
POSES = [
    ('02', 'chi-phai', 'Trình bày thứ bên phải',
     'the body is turned three-quarters toward the right side of the image. The claw on the right side of the image reaches out horizontally and points at the right edge of the image, claw slightly open. The other claw hangs relaxed beside the body. The head turns with the body.',
     '', 'normal, both eyes looking toward the right side of the image.', 'on', 'none.', None),
    ('03', 'chi-trai', 'Trình bày thứ bên trái',
     'the body is turned three-quarters toward the left side of the image. The claw on the left side of the image reaches out horizontally and points at the left edge of the image, claw slightly open. The other claw hangs relaxed beside the body. The head turns with the body.',
     'The letter "S" on the bib still reads correctly, left to right, not mirrored. Draw this pose fresh; do not flip any image.',
     'normal, both eyes looking toward the left side of the image.', 'on', 'none.', None),
    ('04', 'moi-xem', 'Mở checklist, kết quả',
     'facing the viewer almost straight on. Both claws swing out wide to the sides at shoulder height, claws open, a welcoming "here it is" gesture. The body leans back very slightly.',
     '', 'happy.', 'on', 'none.', None),
    ('05', 'hoi', 'Hỏi thay học viên',
     'curious, asking a question. The head tilts about 15 degrees toward the left side of the image. The claw on the left side of the image is raised and lightly touches the side of the helmet near the ear cap, as if scratching its head. The other claw hangs relaxed.',
     '', 'normal, both eyes glancing up and to the side.', 'on', 'none. No question mark.', None),
    ('06', 'suy-ngam', 'Nhắc dừng suy ngẫm',
     'calm and thoughtful. The claw on the right side of the image rests under the bottom of the visor, as if holding a chin. The other claw hangs relaxed beside the body, so the "S" stays visible. The head is raised slightly.',
     '', 'thinking, both eyes looking up toward the bulb.', 'off', 'none.', None),
    ('07', 'khoan-da', 'Nhắc dừng',
     '"wait a moment". Facing the viewer. The claw on the right side of the image is raised straight toward the viewer at face height, wide open, like a stop sign. The other claw stays low beside the body. The body leans back slightly.',
     '', 'normal, steady, looking at the viewer.', 'on', 'none.', None),
    ('08', 'y-tuong', 'Nhận ra, có ý',
     'a sudden idea. Both claws are raised up beside the head, claws open. The body stretches upward a little, as if lifting with excitement.',
     '', 'surprised.', 'bright', 'none.', None),
    ('09', 'dua-checklist', 'Đưa checklist',
     'presenting a checklist, carrying a small clipboard low, below the bib, in front of the white dome, facing the viewer. Each claw clamps one side edge of the clipboard near its top: the edge sits inside the open C of the claw, with one claw tip in front of the clipboard and the other tip behind it, so the clipboard is clearly gripped and carried, not floating. The top edge of the clipboard stays below the bottom of the bib.',
     'The whole letter "S" on the bib is fully visible: nothing covers it.', 'happy.', 'on',
     'a small plain white rounded clipboard, about as wide as the body, with a blue clip and three rows of empty square checkboxes with short grey lines, no words, no letters.', None),
    ('10', 'tich-checklist', 'Đánh dấu checklist',
     'ticking a checklist. Both claws are low, below the bib. The claw on the left side of the image clamps the left edge of a small clipboard in front of the white dome: the edge sits inside the open C of the claw, one tip in front of the clipboard and one behind it. The claw on the right side of the image pinches a navy pen between its two tips and is drawing a blue check mark in the first box. The clipboard and the pen are clearly gripped, not floating. The top edge of the clipboard stays below the bottom of the bib.',
     'The whole letter "S" on the bib is fully visible: nothing covers it.', 'normal, both eyes looking down at the clipboard.', 'on',
     'a small plain white rounded clipboard, about as wide as the body, with a blue clip and three rows of square checkboxes with short grey lines, no words; a navy pen.', None),
    ('11', 'giao-nhiem-vu', 'Giao nhiệm vụ',
     'handing over a task. The body leans slightly forward toward the viewer, offering a card low, below the bib, in front of the white dome. Each claw clamps one side edge of the card: the edge sits inside the open C of the claw, one tip in front of the card and one behind it, so the card is clearly gripped, not floating. The top edge of the card stays below the bottom of the bib.',
     'The whole letter "S" on the bib is fully visible: nothing covers it.', 'happy.', 'on',
     'a small blank white rounded card, about as wide as the body, slightly thick, with a small yellow tab on its top corner. No words, no letters, no envelope.', None),
    ('12', 'an-mung', 'Kết nhịp, hoàn thành',
     'celebrating. Both claws are raised high above the shoulders, claws open. The whole body tilts about 10 degrees and hops upward, so the gap to the shadow is larger than usual.',
     '', 'happy.', 'bright', 'none. No confetti.', None),
    ('13', 'dong-y', 'Khen, đồng ý',
     'approving, "good job". The claw on the right side of the image is raised beside the visor with its two tips pinched together like an OK sign. The other claw hangs relaxed. The head tilts slightly forward, like a nod.',
     '', 'happy.', 'on', 'none.', None),
    ('14', 'lo-ngai', 'Lỗi có thể có',
     'concerned, noticing a possible mistake. Both claws are held close together below the bib, in front of the white dome, so the "S" stays visible. The body shrinks a little and the head lowers slightly. Gentle, not scared.',
     '', 'worried.', 'off', 'none. No warning sign, no sweat drops.', None),
    ('15', 'bay-len', 'Vào khung từ mép dưới',
     'rising upward fast. The body is stretched vertically by about 8% and slightly narrower, keeping its volume. Both claws trail downward below the body. The head tilts up.',
     '', 'surprised.', 'on', 'none. No speed lines, no motion blur.',
     'Full body, centered, generous white margin, nothing cropped, floating high with a faint, small pale-blue shadow far below. Plain pure white background. Square 1:1.'),
    ('16', 'lang-nghe', 'Lắng nghe chuyên gia, CEO',
     'listening attentively to someone on the left. The body is turned three-quarters toward the left side of the image. The claw nearer the viewer is cupped beside the ear cap, as if listening. The other claw hangs relaxed.',
     'The letter "S" on the bib still reads correctly, not mirrored. Do not flip any image.',
     'normal, both eyes looking toward the left side of the image.', 'off', 'none.', None),
]

AUDIT = '''Audit the image you just made against Image 1 and the CHARACTER SPEC. Answer each line with PASS or FAIL and one short reason. Do not redraw yet.
1. Exactly 1 round yellow bulb sphere (not a dome) on exactly 1 short straight blue antenna.
2. Bulb state matches the prompt: off = no rays; on = 4 short rays, 2 per side; bright = 4 longer rays with glow.
3. Round blue helmet with a large white oval visor, thick blue rim, a small ear cap on each side.
4. Exactly 2 navy eyes in the face state the prompt asked for. No mouth, no nose, no eyebrows.
5. Blue egg-shaped body smaller than the head; head about 1.5x wider than the body; head about 45% of total height.
6. White U-shaped bib with one upright, bold, correctly oriented blue "S", fully visible: no claw or prop covers any part of it. No other text, numbers or logos.
7. White half-dome under the body. No legs, no feet, no wheels.
8. 2 yellow ball shoulders, very short blue arm tubes (no longer than a shoulder ball), 2 white C-shaped claws with blue insides. No hands, fingers or elbows.
9. Colors match: blue #1871FE, cool white #EEF2FA, yellow #F8B42F, navy eyes #1B3C8D. White is not cream or grey.
10. Soft matte-glossy plastic 3D render, light from the top-left. No outlines, no metal, no flat cartoon style.
11. Pose, eye direction and props match the prompt, using the left and right of the image. Each held prop is clearly gripped inside a claw (one tip in front, one behind), not floating. Props have no text.
12. Floating with a soft pale-blue shadow below, plain white background, nothing cropped at any edge, image not mirrored.
Then list every FAIL and redraw fixing only those, keeping everything else identical.'''


def prompt(p):
    code, name, viec, pose, extra, face, bulb, prop, tail = p
    s = HEAD + 'Pose: ' + pose + '\n'
    if extra:
        s += extra + '\n'
    s += 'Face: ' + face + '\nBulb: ' + B[bulb] + '\nProp: ' + prop + '\n' + (tail or TAIL)
    return s


SEP = '\n\n' + '=' * 72 + '\n'
txt = ['HOW TO USE: new chat for every image. Attach Image 1 mascot-master.png, Image 2 mascot-character-sheet.png, '
       'Image 3 pose-NN-<name>.png (poses only). Send the CHARACTER SPEC first, then the prompt of one image. '
       'After the image comes back, send the AUDIT block.']
txt.append(SEP + '1. CHARACTER SPEC (send first)\n' + '=' * 72 + '\n' + SPEC)
txt.append(SEP + 'T1 TURNAROUND\n' + '=' * 72 + '\n' + T1)
txt.append(SEP + 'T2 EXPRESSIONS\n' + '=' * 72 + '\n' + T2)
for p in POSES:
    txt.append(SEP + 'P%s %s  (attach pose-%s-%s.png as Image 3)\n' % (p[0], p[1], p[0], p[1]) + '=' * 72 + '\n' + prompt(p))
txt.append(SEP + 'AUDIT (send after each image)\n' + '=' * 72 + '\n' + AUDIT)
open(os.path.join(out, 'mascot-spec-for-ai.txt'), 'w', encoding='utf-8').write('\n'.join(txt) + '\n')

spec = {
    'ten': 'Mascot AI cho CEO', 'ban': '1', 'chot': '2026-11-30',
    'anh_chuan': 'mascot-master.png', 'nguon': 'design system AI for CEO, mascot-hero-t.png',
    'bo_phan': ['bong_den_cau', 'can_anten_1', 'mu_xanh_mat_na_trang_nap_tai', 'mat_vien_thuoc_navy_khong_mieng',
                'than_trung_yem_U_chu_S_dung', 'vai_cau_vang_ong_xanh_ngan_cang_C_trang'],
    'ti_le': {'bong_den_va_anten': 0.18, 'dau': 0.45, 'than_ca_vom': 0.37, 'ngang_dau_tren_ngang_than': 1.5,
              'duong_kinh_bong_den_tren_ngang_dau': 0.25, 'cao_tong_tinh_bang_cao_dau': 2.2},
    'do_tren_anh_goc_px': {'khung': [1254, 1254], 'dinh_bong_den_y': 103, 'dinh_mu_y': 262, 'day_mu_y': 656,
                           'day_vom_y': 965, 'mu_x': [333, 862], 'than_x': [437, 790]},
    'mau': {'xanh': '#1871FE', 'xanh_toi': '#0A57DB', 'xanh_sang': '#4F95F2', 'trang': '#EEF2FA',
            'trang_bong': '#C0D1F1', 'vang': '#F8B42F', 'vang_sang': '#FEE371', 'tia': '#FDAF07', 'mat': '#1B3C8D'},
    'ti_le_mau': {'trang': 0.55, 'xanh': 0.33, 'vang': 0.07, 'navy': 0.04},
    'mat': ['normal', 'happy', 'surprised', 'thinking', 'worried', 'blink (chỉ trong phim)'],
    'bong_den': {'off': 'không tia', 'on': '4 tia ngắn', 'bright': '4 tia dài + quầng'},
    'khung_pose_ban_giao': {'canvas': [2048, 2048], 'cao_mascot_px': 1500, 'nen': 'trong suốt', 'bong_do': 'bỏ, kit tự vẽ'},
    'pose': [{'ma': 'P01', 'ten': 'chuan', 'viec': 'Mặc định', 'mat': 'normal', 'bong_den': 'on', 'file': 'mascot-master.png'}] + [
        {'ma': 'P' + p[0], 'ten': p[1], 'viec': p[2], 'mat': p[5].split(',')[0].rstrip('.'), 'bong_den': p[6],
         'so_do': 'pose-%s-%s.png' % (p[0], p[1]), 'file': 'mascot-pose-%s-%s.png' % (p[0], p[1]), 'trang_thai': 'chờ tạo'}
        for p in POSES],
    'khong_bao_gio': ['miệng', 'chân', 'ngón tay', 'khuỷu tay', 'bóng đèn dẹt', 'đổi số tia', 'lật ngang ảnh',
                      'chữ khác ngoài S', 'quần áo, phụ kiện', 'nét viền, hoạt hình phẳng', 'đứng trên đất', 'nền xanh dương'],
}
json.dump(spec, open(os.path.join(out, 'mascot-spec.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(POSES))
