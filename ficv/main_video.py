'''FICCI award video, 16:9.   python ficv/main_video.py VOICE_DIR OUT.mp4 [--stills t1,t2,...]'''
import os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from kit import *

VD = sys.argv[1]; OUT = sys.argv[2]
W, H, FPS = 1920, 1080, 30
WD = Words(f'{VD}/words.json', VD)
IDS = [f'm{i:02d}' for i in range(1, 15)]
LEAD, GAP, TAIL, XF = 0.35, 0.55, 3.2, 0.45
SS_ = lambda n: cv2.imread(SS + n)

class Scene:
    def __init__(s, sid, dur): s.sid, s.dur = sid, dur
    def w(s, word, n=1, exact=False):
        k = 0
        for t, a, b in WD.w[s.sid]['words']:
            tt = t.strip('.,!?:;').lower()
            if (tt == word.lower()) if exact else tt.startswith(word.lower()):
                k += 1
                if k == n: return a + s.off
        raise KeyError(f'{s.sid}: {word}')

def lower_third(f, t, title, sub, t0=0.4, y=800, sub_col=GOLD, size=62):
    bottom_shade(f, 1080 - y + 170, 0.95, 0.9)
    a = appear(t, t0); put_text(f, title, 110, y, a, 26, k='b', size=size)
    put_text(f, sub, 112, y + int(size * 1.25), appear(t, t0 + 0.3), 20, k='isb', size=36, color=sub_col)
def chip(f, s, x, y, a=1.0, size=32, k='isb', fill=(16, 22, 64, 215), outline=TEAL, color=WHITE, padx=26, pady=12):
    tw, th = text_size(s, k=k, size=size, shadow=False)
    p = panel(tw + 2 * padx, th + 2 * pady, r=(th + 2 * pady) // 2, fill=fill, outline=outline)
    blend(f, p, x, y + (1 - a) * 14, a); put_text(f, s, x + padx, y + pady - 2 + (1 - a) * 14, a, k=k, size=size, color=color, shadow=False)
    return tw + 2 * padx
def bullet(f, s, x, y, a, size=42, color=WHITE, dot=TEAL, k='isb', max_w=None):
    if a <= 0: return
    cv2.circle(f, (x + 12, int(y + size * 0.62 + (1 - a) * 18)), 10, dot[::-1], -1, cv2.LINE_AA) if a > 0.5 else None
    put_text(f, s, x + 40, y, a, 18, k=k, size=size, color=color, max_w=max_w)

class Hook(Scene):                                    # m01: the award on stage
    def setup(s):
        s.kb = KB(photo('stage'), W, H, 1.0, 1.10, (0.5, 0.52), (0.47, 0.47), s.dur)
    def frame(s, t):
        f = s.kb.frame(t); bottom_shade(f, 430, 0.95); left_shade(f, 700, 0.3)
        chip(f, '16 December 2026  |  New Delhi', 110, 80, appear(t, 0.2))
        put_text(f, '2nd RUNNER-UP', 108, 735, appear(t, 0.5), 40, k='b', size=118, color=GOLD)
        put_text(f, 'FICCI Poster Presentation Competition 2026', 114, 885, appear(t, 1.0), 24, k='m', size=46)
        put_text(f, 'Award presented by Shri Taranjit Singh Sandhu, Lieutenant Governor of Delhi', 114, 955,
                 appear(t, s.w('received') - 0.2), 20, k='isb', size=34, color=SOFT)
        return f

class Intro(Scene):                                   # m02: who I am
    def setup(s):
        s.bg = blurred_bg(photo('plaque'), W, H, 0.35); s.cx, s.cy, s.cw, s.ch = 1200, 60, 540, 960
        shadow_into(s.bg, s.cx, s.cy, s.cw, s.ch); s.m = rr_mask(s.cw, s.ch, 26)
        s.kb = KB(photo('plaque'), s.cw, s.ch, 1.0, 1.07, (0.5, 0.45), (0.5, 0.42), s.dur)
    def frame(s, t):
        f = s.bg.copy(); put_card(f, s.kb.frame(t), s.cx, s.cy, s.m)
        put_text(f, "Hi, I'm", 130, 250, appear(t, 0.1), 20, k='m', size=54, color=SOFT)
        put_text(f, 'P Om Shiva', 126, 318, appear(t, 0.35), 30, k='b', size=112)
        put_text(f, 'M.Tech CSE (2nd year)', 132, 480, appear(t, 0.9), 20, k='isb', size=44, color=GOLD)
        put_text(f, 'Pondicherry University', 132, 540, appear(t, 1.1), 20, k='isb', size=44)
        chip(f, 'Welcome to TechVibe24', 130, 640, appear(t, s.w('welcome')), size=34, fill=(46, 196, 182, 235), outline=None, color=NAVY, k='ib')
        x = 130
        for word, lab in (('project', 'The project'), ('journey', 'The journey'), ('big', 'The award on stage')):
            x += chip(f, lab, x, 790, appear(t, s.w(word)), size=32) + 18
        return f

class Event(Scene):                                   # m03: the summit, then our board
    def setup(s):
        s.tB = s.w('and', 2, exact=True) - 0.15
        s.a = KB(photo('group'), W, H, 1.18, 1.24, (0.40, 0.42), (0.60, 0.44), s.tB + 0.5)
        s.b = KB(photo('board'), W, H, 1.0, 1.12, (0.5, 0.19), (0.5, 0.17), s.dur - s.tB + 0.5)
    def frame(s, t):
        if t < s.tB + 0.45:
            f = s.a.frame(t); lower_third(f, t, 'FICCI Bharat Innovation Summit 2026', 'Unlocking India\u2019s Innovation Potential', y=770)
            x = 112
            for word, lab in (('BITS', 'BITS Pilani'), ('Chandigarh', 'Chandigarh University'), ('Patil', 'D.Y. Patil International University')):
                x += chip(f, lab, x, 950, appear(t, s.w(word) - 0.1), size=30) + 16
        if t >= s.tB:
            g = s.b.frame(t - s.tB); chip(g, 'Our board at the summit', 110, 80, appear(t - s.tB, 0.3), size=34, k='ib', fill=(247, 179, 43, 240), outline=None, color=NAVY)
            k = ease((t - s.tB) / 0.45); f = g if k >= 1 else cv2.addWeighted(f, 1 - k, g, k, 0)
        return f

class Problem(Scene):                                 # m04: the numbers
    def setup(s):
        s.bg = blurred_bg(crop(photo('board'), 0.15, 0.22, 0.78, 0.62), W, H, 0.22, tint_a=0.55)
        try: s.t1, s.t2 = s.w('44'), s.w('30')
        except KeyError: s.t1, s.t2 = s.w('only', 1), s.w('only', 2)
    def stat(s, f, t, t0, val, desc, x):
        a = appear(t, t0 - 0.3)
        if a <= 0: return
        blend(f, panel(780, 330, 26, (16, 22, 64, 225), TEAL), x, 300 + (1 - a) * 20, a)
        v = val * ease((t - t0 + 0.1) / 1.1)
        put_text(f, f'{v:.1f}%', x + 44, 318, a, k='b', size=150, color=GOLD)
        put_text(f, desc, x + 48, 515, a, k='isb', size=33, max_w=720)
    def frame(s, t):
        f = s.bg.copy()
        put_text(f, 'THE PROBLEM', 130, 100, appear(t, 0.1), k='ib', size=32, color=TEAL)
        put_text(f, 'Our poster started with a real problem', 128, 145, appear(t, 0.25), 20, k='b', size=64)
        ta = s.w('Annual') - 0.2; k = appear(t, ta) * (1 - appear(t, s.t1 - 0.6, 0.35))
        if k > 0:
            bw, _ = text_size('ASER 2024', k='b', size=150); put_text(f, 'ASER 2024', (W - bw) // 2, 330, k, 24, k='b', size=150, color=GOLD)
            sub = 'Annual Status of Education Report'; sw_, _ = text_size(sub, k='isb', size=44); put_text(f, sub, (W - sw_) // 2, 530, k, 18, k='isb', size=44)
            r = 'Rural India'; rw, _ = text_size(r, k='isb', size=38, shadow=False)
            chip(f, r, (W - rw - 52) // 2, 620, k * appear(t, s.w('rural') - 0.2), size=38)
        s.stat(f, t, s.t1, 44.8, 'of Class 5 children can read a Class 2 text', 130)
        s.stat(f, t, s.t2, 30.7, 'of Class 5 children can do a simple division', 1010)
        put_text(f, 'Source: ASER 2024 (Annual Status of Education Report), rural India', 132, 655, appear(t, s.t1 + 0.6), k='im', size=28, color=SOFT)
        a = appear(t, s.w('crowded') - 0.3)
        if a > 0:
            blend(f, panel(1660, 200, 26, (247, 179, 43, 240)), 130, 760 + (1 - a) * 20, a)
            put_text(f, 'Science and maths reach children as dry pages to memorise.', 172, 790, a, k='b', size=44, color=NAVY, shadow=False)
            put_text(f, 'In crowded classrooms, teachers cannot see what each child has understood.', 174, 862, appear(t, s.w('teachers') - 0.2), k='isb', size=34, color=NAVY, shadow=False)
        return f

class Built(Scene):                                   # m05: Story Teacher
    def setup(s):
        s.bg = solid_bg(W, H); s.ph, s.pm = phone_frame(SS_('16-mobile-home.png'), 930)
        s.px, s.py = 1250, 75; shadow_into(s.bg, s.px, s.py, s.ph.shape[1], s.ph.shape[0], r=60)
    def frame(s, t):
        f = s.bg.copy(); a = appear(t, 0.0, 0.6)
        put_card(f, s.ph, s.px, int(s.py + (1 - a) * 40), s.pm, a)
        put_text(f, 'So I built', 130, 190, appear(t, 0.1), 20, k='m', size=52, color=SOFT)
        put_text(f, 'Story Teacher', 126, 255, appear(t, 0.45), 30, k='b', size=124, color=GOLD)
        put_text(f, 'Fact-grounded generative AI for story-based learning', 132, 420, appear(t, 0.9), 16, k='im', size=34, color=SOFT)
        bullet(f, 'Any topic', 130, 530, appear(t, s.w('types') - 0.1))
        bullet(f, 'Ages 3 to 18: play school to Class 12', 130, 615, appear(t, s.w('picks') - 0.1))
        bullet(f, 'The child becomes the hero of the story', 130, 700, appear(t, s.w('Add') - 0.1))
        return f

class Features(Scene):                                # m06: one topic in, a full lesson out
    ITEMS = [('narrated', 'Story video with captions', '19-story-video-scene.png'), ('picture', 'A picture of how it works', '05-picture-cycle.png'),
             ('matching', 'A matching game', '07-game-finished-stars.png'), ('quiz', 'A quiz with kind feedback', '09-quiz-kind-feedback.png'),
             ('learning', 'A report for parents and teachers', '10-parent-teacher-report.png')]
    def setup(s):
        s.bg = solid_bg(W, H); s.fr = []
        for word, lab, fn in s.ITEMS:
            sh_ = SS_(fn); bw = min(1060, int(760 * sh_.shape[1] / sh_.shape[0]))
            im, m = browser_frame(sh_, bw); s.fr.append((s.w(word) - 0.2, lab, im, m))
        s.pos = [(1310 - x[2].shape[1] // 2, 230) for x in s.fr]
        shadow_into(s.bg, s.pos[0][0], 230, s.fr[0][2].shape[1], s.fr[0][2].shape[0])
    def frame(s, t):
        f = s.bg.copy()
        put_text(f, 'One topic in. A full lesson out.', 110, 90, appear(t, 0.05), 20, k='b', size=58)
        cur = max([i for i, x in enumerate(s.fr) if t >= x[0]] or [-1])
        for i, (t0, lab, im, m) in enumerate(s.fr):
            a = appear(t, t0)
            if a <= 0: continue
            y = 250 + i * 128
            if i == cur: blend(f, panel(660, 104, 22, (247, 179, 43, 235)), 90, y - 14, a)
            cv2.circle(f, (150, y + 38), 26, (NAVY if i == cur else TEAL)[::-1], -1, cv2.LINE_AA)
            put_text(f, str(i + 1), 141 if i else 143, y + 14, a, k='ib', size=34, color=WHITE if i == cur else NAVY, shadow=False)
            put_text(f, lab, 196, y + 14, a, k='isb', size=34, max_w=560, color=NAVY if i == cur else WHITE, shadow=False)
        if cur >= 0:
            t0, lab, im, m = s.fr[cur]; k = ease((t - t0) / 0.4)
            g = f.copy(); put_card(g, im, *s.pos[cur], m, 1.0)
            if cur > 0 and k < 1:
                pt, _, pim, pm = s.fr[cur - 1]; put_card(f, pim, *s.pos[cur - 1], pm, 1.0)
            f = g if (k >= 1 or cur == 0 and k >= 1) else cv2.addWeighted(f, 1 - k, g, k, 0)
        return f

class Special(Scene):                                 # m07: what makes it special
    TILES = [('One', '1 AI call', 'Gemini builds the whole lesson as structured data'),
             ('Facts', 'Fact-checked', 'Google Search grounding, with sources listed in the report'),
             ('safety', 'Safe', 'A safety filter blocks unsafe topics'),
             ('every', 'Validated', 'Every AI answer is checked before a child sees it'),
             ('phone', 'Phone-ready', 'Runs in a phone browser and follows WCAG accessibility'),
             ('245', '245+ tests', 'Automated tests run on every update')]
    def setup(s):
        s.bg = blurred_bg(SS_('02-story-part1-compare.png'), W, H, 0.3, tint_a=0.6)
        s.tt = []
        for word, a, b in s.TILES:
            try: s.tt.append(s.w(word) - 0.15)
            except KeyError: s.tt.append(None)
        for i, v in enumerate(s.tt):
            if v is None: s.tt[i] = (s.tt[i - 1] or 0.5) + 1.5
    def frame(s, t):
        f = s.bg.copy()
        put_text(f, 'What makes it special?', 125, 95, appear(t, 0.05), 20, k='b', size=66)
        for i, ((word, big, small), t0) in enumerate(zip(s.TILES, s.tt)):
            a = appear(t, t0)
            if a <= 0: continue
            x = 125 + (i % 3) * 570; y = 260 + (i // 3) * 340
            blend(f, panel(530, 300, 24, (16, 22, 64, 235), TEAL), x, y + (1 - a) * 24, a)
            put_text(f, big, x + 36, y + 34 + (1 - a) * 24, a, k='b', size=58, color=GOLD)
            put_text(f, small, x + 38, y + 130 + (1 - a) * 24, a, k='isb', size=33, max_w=460)
        return f

class Journey(Scene):                                 # m08: Rank 2, shortlisted, runner-up
    NODES = [('Rank 2', 'PromptWars \u00d7 The Prompt Arena', 'Pondicherry University, Hack2Skill and Google for Developers'),
             ('Shortlisted', 'FICCI Poster Presentation Competition', 'New Delhi'),
             ('2nd Runner-Up', 'FICCI Bharat Innovation Summit 2026', '16 December 2026')]
    def setup(s):
        s.bg = blurred_bg(photo('board'), W, H, 0.3, tint_a=0.55)
        s.tn = [0.4, s.w('Then') - 0.1, s.dur - 1.9]; s.tteam = s.w('team') - 0.1
    def frame(s, t):
        f = s.bg.copy(); xs = [330, 960, 1590]; y = 330
        put_text(f, 'The journey', 125, 95, appear(t, 0.05), 20, k='b', size=66)
        for i in range(2):
            k = ease((t - s.tn[i + 1] + 0.6) / 0.6)
            if k > 0: cv2.line(f, (xs[i] + 30, y), (int(xs[i] + 30 + (xs[i + 1] - xs[i] - 60) * k), y), TEAL[::-1], 6, cv2.LINE_AA)
        for i, ((big, mid, small), t0) in enumerate(zip(s.NODES, s.tn)):
            a = appear(t, t0)
            if a <= 0: continue
            cv2.circle(f, (xs[i], y), int(28 * a), GOLD[::-1], -1, cv2.LINE_AA)
            px = xs[i] - 280; blend(f, panel(560, 330, 24, (16, 22, 64, 235), TEAL if i < 2 else GOLD), px, y + 60 + (1 - a) * 24, a)
            bw, _ = text_size(big, k='b', size=60); put_text(f, big, xs[i] - bw // 2, y + 90 + (1 - a) * 24, a, k='b', size=60, color=GOLD)
            mw, _ = text_size(mid, k='isb', size=32, max_w=500, align='center')
            put_text(f, mid, xs[i] - mw // 2, y + 190 + (1 - a) * 24, a, k='isb', size=32, max_w=500, align='center')
            sw_, _ = text_size(small, k='im', size=27, max_w=500, align='center')
            put_text(f, small, xs[i] - sw_ // 2, y + 285 + (1 - a) * 24, a, k='im', size=27, color=SOFT, max_w=500, align='center')
        a = appear(t, s.tteam)
        if a > 0:
            lab = 'Team: P Om Shiva & Chintha Hasa Sri'; tw, _ = text_size(lab, k='m', size=40, shadow=False)
            chip(f, lab, (W - tw - 60) // 2, 870, a, size=40, k='m', fill=(247, 179, 43, 240), outline=None, color=NAVY, padx=30)
        return f

class Presenting(Scene):                              # m09: beside our poster
    def setup(s):
        s.bg = blurred_bg(photo('beside'), W, H, 0.35); s.cx, s.cy, s.cw, s.ch = 130, 60, 720, 960
        shadow_into(s.bg, s.cx, s.cy, s.cw, s.ch); s.m = rr_mask(s.cw, s.ch, 26)
        s.kb = KB(photo('beside'), s.cw, s.ch, 1.0, 1.1, (0.5, 0.5), (0.45, 0.42), s.dur)
    def frame(s, t):
        f = s.bg.copy(); put_card(f, s.kb.frame(t), s.cx, s.cy, s.m)
        put_text(f, 'ON THE DAY', 960, 250, appear(t, 0.1), k='ib', size=32, color=TEAL)
        put_text(f, 'Presenting Story Teacher', 956, 300, appear(t, 0.3), 24, k='b', size=82, max_w=860)
        put_text(f, 'to the judges and visitors, next to work from some of India\u2019s top institutes', 960, 520, appear(t, s.w('judges') - 0.3), 18, k='im', size=38, color=SOFT, max_w=820)
        chip(f, 'Application No. 374  |  Pondicherry University', 960, 720, appear(t, 1.2), size=30)
        return f

class Award(Scene):                                   # m10: valedictory session, then the award
    def setup(s):
        s.tB = s.w('walked') - 0.25
        s.a = KB(photo('stagewide'), W, H, 1.0, 1.08, (0.5, 0.5), (0.5, 0.46), s.tB + 0.5)
        s.b = KB(photo('stage'), W, H, 1.02, 1.16, (0.47, 0.50), (0.42, 0.42), s.dur - s.tB + 0.5)
    def frame(s, t):
        if t < s.tB + 0.45:
            f = s.a.frame(t); lower_third(f, t, 'Valedictory Session', 'FICCI Bharat Innovation Summit 2026  |  16 December 2026', y=820)
        if t >= s.tB:
            tb = t - s.tB; g = s.b.frame(tb)
            lower_third(g, tb, 'Award from Shri Taranjit Singh Sandhu', 'Lieutenant Governor of Delhi', t0=0.3, y=820, sub_col=GOLD)
            chip(g, '2nd RUNNER-UP', 110, 80, appear(tb, 0.6), size=40, k='b', fill=(247, 179, 43, 240), outline=None, color=NAVY, padx=30)
            k = ease(tb / 0.45); f = g if k >= 1 else cv2.addWeighted(f, 1 - k, g, k, 0)
        return f

class Certificate(Scene):                             # m11
    def setup(s):
        s.bg = blurred_bg(photo('cert'), W, H, 0.3, tint_a=0.55); s.cx, s.cy, s.cw, s.ch = 200, 70, 1520, 855
        shadow_into(s.bg, s.cx, s.cy, s.cw, s.ch); s.m = rr_mask(s.cw, s.ch, 22)
        s.kb = KB(photo('cert'), s.cw, s.ch, 1.02, 1.12, (0.5, 0.5), (0.5, 0.42), s.dur)
    def frame(s, t):
        f = s.bg.copy(); put_card(f, s.kb.frame(t), s.cx, s.cy, s.m)
        lab = 'Certificate of Recognition  |  FICCI Bharat Innovation Summit 2026'; tw, _ = text_size(lab, k='isb', size=32, shadow=False)
        chip(f, lab, (W - tw - 52) // 2, 965, appear(t, 0.4), size=32)
        return f

class Winners(Scene):                                 # m12
    def setup(s): s.kb = KB(photo('winners'), W, H, 1.05, 1.32, (0.45, 0.5), (0.75, 0.56), s.dur)
    def frame(s, t):
        f = s.kb.frame(t); lower_third(f, t, 'With the winners and guests', 'Pondicherry University on the national stage', y=820); return f

class Thanks(Scene):                                  # m13
    def setup(s):
        s.bg = blurred_bg(photo('certppl'), W, H, 0.32); s.cx, s.cy, s.cw, s.ch = 1250, 60, 540, 960
        shadow_into(s.bg, s.cx, s.cy, s.cw, s.ch); s.m = rr_mask(s.cw, s.ch, 26)
        s.kb = KB(photo('certppl'), s.cw, s.ch, 1.0, 1.06, (0.5, 0.48), (0.5, 0.45), s.dur)
        s.tm = s.w('My') - 0.2
    def frame(s, t):
        f = s.bg.copy(); put_card(f, s.kb.frame(t), s.cx, s.cy, s.m)
        put_text(f, 'Thank you', 120, 90, appear(t, 0.05), 24, k='b', size=100, color=GOLD)
        items = [('Fikki', 'FICCI'), ('teammate', 'My teammate Chintha Hasa Sri'), ('Department', 'Department of Computer Science, Pondicherry University'), ('everyone', 'Everyone who supported us')]
        y = 270
        for word, lab in items:
            bullet(f, lab, 120, y, appear(t, s.w(word) - 0.15), size=38, max_w=1000); y += 76 if len(lab) < 46 else 120
        a = appear(t, s.tm)
        if a > 0:
            blend(f, panel(1060, 220, 26, (247, 179, 43, 240)), 120, 770 + (1 - a) * 20, a)
            put_text(f, 'Build something that solves a real problem.', 160, 802 + (1 - a) * 20, a, k='b', size=42, color=NAVY, shadow=False)
            put_text(f, 'It can take you from your classroom to a national stage.', 162, 880 + (1 - a) * 20, appear(t, s.w('It') - 0.2), k='isb', size=34, color=NAVY, shadow=False)
        return f

class End(Scene):                                     # m14 + tail
    def setup(s):
        s.bg = solid_bg(W, H); s.ph, s.pm = phone_frame(SS_('21-mobile-story-video.png'), 900)
        s.px, s.py = 1290, 90; shadow_into(s.bg, s.px, s.py, s.ph.shape[1], s.ph.shape[0], r=60)
        s.ts = s.w('If') - 0.2
    def frame(s, t):
        f = s.bg.copy(); a = appear(t, 0.0, 0.6); put_card(f, s.ph, s.px, int(s.py + (1 - a) * 40), s.pm, a)
        put_text(f, 'Try Story Teacher', 120, 150, appear(t, 0.1), 24, k='b', size=96)
        chip(f, 'story-teacher.vercel.app', 120, 300, appear(t, 0.5), size=50, k='b', fill=(16, 22, 64, 235), outline=GOLD, color=GOLD, padx=34, pady=16)
        put_text(f, 'Link in the description', 124, 445, appear(t, s.w('link') - 0.2), k='im', size=36, color=SOFT)
        chip(f, 'Subscribe to TechVibe24', 120, 540, appear(t, s.ts), size=48, k='b', fill=(204, 0, 0, 245), outline=None, padx=36, pady=16)
        put_text(f, 'Like  |  Share  |  Subscribe', 124, 660, appear(t, s.ts + 0.5), k='isb', size=34, color=SOFT)
        put_text(f, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University. Voiceover is AI-generated.', 122, 900, appear(t, 0.8), k='im', size=26, color=SOFT, max_w=1050)
        put_text(f, 'Story Teacher \u00a9 P Om Shiva. All rights reserved.', 122, 975, appear(t, 1.0), k='im', size=26, color=SOFT)
        fo = (t - (s.dur - 1.0)) / 1.0
        if fo > 0: f = (f.astype(np.float32) * (1 - ease(fo))).astype(np.uint8)
        return f

CLASSES = [Hook, Intro, Event, Problem, Built, Features, Special, Journey, Presenting, Award, Certificate, Winners, Thanks, End]

# ---------- timeline ----------
starts, scenes, t = {}, [], 0.0
for i, (sid, C) in enumerate(zip(IDS, CLASSES)):
    d = WD.dur(sid); off = LEAD if i == 0 else 0.0
    sd = off + d + (TAIL if sid == IDS[-1] else GAP)
    sc = C(sid, sd); sc.off = off; sc.start = t; sc.vstart = t + off; scenes.append(sc); t += sd
TOTAL = t
for sc in scenes: sc.setup()
def frame_at(T):
    i = max(k for k, sc in enumerate(scenes) if sc.start <= T + 1e-9)
    sc = scenes[i]; f = sc.frame(T - sc.start)
    if i + 1 < len(scenes):
        nx = scenes[i + 1]; k = (T - (nx.start - XF)) / XF
        if k > 0: f = cv2.addWeighted(f, 1 - ease(k), nx.frame(T - nx.start), ease(k), 0)
    return f

if '--stills' in sys.argv:
    ts = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]
    os.makedirs(OUT, exist_ok=True)
    for T in ts: cv2.imwrite(f'{OUT}/still_{T:07.2f}.jpg', frame_at(T), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print('total', round(TOTAL, 2)); sys.exit()

# ---------- audio: voice at its places, soft music under it ----------
def dec(p):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'])
    return np.frombuffer(raw, np.float32)
SR = 44100; n = int(TOTAL * SR) + SR; voice = np.zeros(n, np.float32)
for sc in scenes:
    v = dec(f'{VD}/{sc.sid}.mp3'); i = int(sc.vstart * SR); voice[i:i + len(v)] += v[:n - i]
work = os.path.dirname(OUT) or '.'; mw = f'{work}/music_main.wav'
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'music.py'), str(TOTAL + 1), mw], check=True)
mus = dec(mw)[:n]; mus = np.pad(mus, (0, n - len(mus)))
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same'); duck = np.where(env > 0.01, 0.30, 0.62).astype(np.float32)
duck = np.convolve(duck, np.ones(13230) / 13230, 'same')                  # smooth 0.3 s
mix = voice + mus * 0.20 * duck
pre = f'{work}/mix_main_pre.wav'
import wave
with wave.open(pre, 'wb') as w_:
    w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
import json as _j, re
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = _j.loads(m[m.rindex('{'):])
aud = f'{work}/mix_main.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', aud], check=True)

# ---------- video ----------
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', aud,
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                      '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for k in range(N):
    p.stdin.write(frame_at(k / FPS).tobytes())
    if k % 600 == 0: print('frame', k, '/', N, flush=True)
p.stdin.close(); p.wait()
open(f'{work}/timeline_main.json', 'w').write(_j.dumps({sc.sid: [round(sc.start, 3), round(sc.vstart, 3)] for sc in scenes} | {'total': TOTAL}))
print('done', OUT, round(TOTAL, 2))
