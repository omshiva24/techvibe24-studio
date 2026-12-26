'''Compile every program in code/ with gcc -Wall -Wextra, run it, and save its exact output (with typed input echoed) to code/out/NAME.txt.
python cvv/run_c.py'''
import os, subprocess, glob, tempfile, pexpect, sys
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/code'; OUT = f'{C}/out'; os.makedirs(OUT, exist_ok=True)
INPUTS = {'io': ['21', 'Ravi']}
ARGS = {'cmdargs': ['hello', '42']}
EXPECT_WARN = {'tricky', 'macro', 'fallthrough'}       # these show traps on purpose
bad = 0
for src in sorted(glob.glob(f'{C}/*.c')):
    name = os.path.basename(src)[:-2]
    exe = f'/tmp/cvv_{name}'
    r = subprocess.run(['gcc', '-std=c11', '-Wall', '-Wextra', '-O0', src, '-o', exe], capture_output=True, text=True)
    if r.returncode: print('COMPILE FAIL', name, r.stderr); bad += 1; continue
    if r.stderr.strip() and name not in EXPECT_WARN: print('WARN', name, r.stderr.strip()[:300])
    with tempfile.TemporaryDirectory() as d:
        if name in INPUTS:
            ch = pexpect.spawn(exe, cwd=d, encoding='utf-8', timeout=5); log = []
            for v in INPUTS[name]:
                ch.expect(r': $'); log.append(ch.before + ch.after); ch.sendline(v)
            ch.expect(pexpect.EOF); log.append(ch.before)
            text = ''.join(log).replace('\r\n', '\n')
        else:
            import shutil; shutil.copy(exe, f'{d}/{name}')
            text = subprocess.run([f'./{name}'] + ARGS.get(name, []), cwd=d, capture_output=True, text=True, timeout=5).stdout
    open(f'{OUT}/{name}.txt', 'w').write(text)
print('programs', len(glob.glob(f'{C}/*.c')), 'failures', bad)
