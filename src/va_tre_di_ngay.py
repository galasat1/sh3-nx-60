#!/usr/bin/env python3
"""va_tre_di_ngay.py ds1|ds2|ds3|sh3 [--xem|--tra] [--goc <cay ma>]
Khung TRE (qua 33,3 ms) duoc hien ngay, khong phai dung cho nhip man hinh ke tiep.
Benh: viec 34,5-48 ms deu thanh 50 ms = dung 20,0 fps; luong hinh cho khong 8-15 ms moi khung. Kiem: log ds "chu ky that ... 3:186",
      log sh3 "[renut] game thread ... ms a frame paced; N frames late" (N ~ so khung).
Dead Space: ham doi nhip cua Direct3D nhan nguong "khung tre duoc di ngay neu moi qua X % nhip" (8 bit thap cua r3); dat X = 100.
SH3: bat san che do g_vsync_relaxed cua sa2_renut_pacing.cpp (ban port dat cung = tat).
KHONG doi: tran 30 fps, dong ho game, hinh, xung. Thu: thu_tre_di_ngay.py. CHUA chay tren Switch.
Tat khi choi (Dead Space): them  dsN_tre_di_ngay = false  vao toml."""
import sys, os, shutil
G = {'ds1': ('~/ds_nx/ds1-nx', 'ds1/src/ds1_game_cpu.cpp', 'sub_82404268', 'DS1'),
     'ds2': ('~/ds_nx/ds2-nx', 'deadspace2/src/ds2_audio.cpp', 'D3D__SwapCallback', 'DS2'),
     'ds3': ('~/ds_nx/ds3-nx', 'ds3/src/ds3_game_cpu.cpp', 'sub_88A2E020', 'DS3'),
     'sh3': ('~/sh3_lsfg/src', 'app/src/renut_engine/sh3_compat/sh3_compat.cpp', '', '')}
DS = '''
// ---- va_tre_di_ngay (Me, 26/12/2026): a late frame is shown at once. Direct3D's swap callback gets, in the low byte of its
// parameter, how far into a refresh (percent) a late frame may still be shown; past it the frame waits for the next
// refresh, so 34-49 ms of work all became 50 ms (20.0 fps). Here the image goes out on its own thread: nothing tears.
REXCVAR_DEFINE_BOOL({n}_tre_di_ngay, true, "{N}", "Khung tre (qua 33,3 ms) hien ngay, khong cho nhip man hinh ke tiep");
REX_EXTERN(__imp__{f});
REX_EXTERN({f}) {{
  if (REXCVAR_GET({n}_tre_di_ngay)) ctx.r3.u64 = (ctx.r3.u64 & ~0xFFull) | 100;
  __imp__{f}(ctx, base);
}}
'''
SH_CU = '"SA2\'s relaxed vsync (not in SH3)"};'; SH_MOI = '"SA2\'s relaxed vsync (va_tre_di_ngay: bat, khung tre di ngay)", true};'
g = sys.argv[1]; goc, f, h, N = G[g]
if '--goc' in sys.argv: goc = sys.argv[sys.argv.index('--goc') + 1]
p = os.path.join(os.path.expanduser(goc), f); bk = p + '.goc_tre'
if '--tra' in sys.argv: shutil.copyfile(bk, p); os.utime(p); sys.exit('da tra ' + p)
if not os.path.exists(p): sys.exit('KHONG THAY ' + p)
t = open(p, newline='').read()
if 'va_tre_di_ngay' in t: sys.exit('da va san ' + p)
if g == 'sh3':
    if t.count(SH_CU) != 1: sys.exit('KHAC: khong thay dung cho can va')
    u = t.replace(SH_CU, SH_MOI)
else:
    if h in t: sys.exit('KHAC: da co moc ' + h)
    u = t.rstrip('\n') + '\n' + DS.format(n=g, N=N, f=h)
if '--xem' in sys.argv: sys.exit('va duoc ' + p)
if not os.path.exists(bk): shutil.copyfile(p, bk)
open(p, 'w', newline='').write(u); print('DA VA', p)
