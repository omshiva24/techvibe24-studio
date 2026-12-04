'''Every worked example of the HCI one-shot, computed and checked here (python3 hc_numericals.py prints them all).'''
import math
from scipy import stats

# ------------------------------------------------------------------ UNIT 2: usability measures
def sus(resp):
    '''System Usability Scale: 10 answers on a 1-5 scale'''
    odd = [resp[i] - 1 for i in range(0, 10, 2)]; even = [5 - resp[i] for i in range(1, 10, 2)]
    return odd, even, (sum(odd) + sum(even)) * 2.5
def rel_lum(hexc):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)
def contrast(a, b):
    la, lb = sorted([rel_lum(a), rel_lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

# ------------------------------------------------------------------ UNIT 3: KLM, Fitts, Hick-Hyman
KLM = {'K': 0.20, 'P': 1.10, 'H': 0.40, 'M': 1.35, 'B': 0.10, 'BB': 0.20}
def klm(seq):
    '''seq: list of (operator, count, note)'''
    rows = [(op, n, note, round(KLM[op] * n, 2)) for op, n, note in seq]
    return rows, round(sum(r[3] for r in rows), 2)
def fitts_id(D, W): return math.log2(D / W + 1)
def fitts_mt(a, b, D, W): return a + b * fitts_id(D, W)
def hick_rt(a, b, n): return a + b * math.log2(n + 1)
def hyman_H(ps): return sum(p * math.log2(1 / p + 1) for p in ps)
def keyboard_mt(layout, x, W, P, a, b):
    '''average movement time of a 1-row layout (keys at x positions), digraph probabilities P[(i, j)]'''
    pos = {k: x[i] for i, k in enumerate(layout)}; rows = []
    for (i, j), p in P.items():
        D = abs(pos[i] - pos[j]); mt = a + b * math.log2(D / W + 1); rows.append((i + j, p, D, round(mt, 1), round(p * mt, 2)))
    return rows, round(sum(r[4] for r in rows), 2)

# ------------------------------------------------------------------ UNIT 4: how many evaluators / users
def found(n, lam=0.31): return 1 - (1 - lam) ** n

# ------------------------------------------------------------------ UNIT 5: experiments and one-way ANOVA
def latin(n):
    return [[(i + j) % n for j in range(n)] for i in range(n)]
def balanced_latin(n):
    first = [0]; lo, hi = 1, n - 1
    for k in range(1, n):
        if k % 2: first.append(lo); lo += 1
        else: first.append(hi); hi -= 1
    return [[(v + i) % n for v in first] for i in range(n)]
def mean_sd(xs):
    m = sum(xs) / len(xs); var = sum((x - m) ** 2 for x in xs) / (len(xs) - 1); return m, math.sqrt(var)
def anova1(groups):
    allx = [x for g in groups for x in g]; N = len(allx); k = len(groups); gm = sum(allx) / N
    means = [sum(g) / len(g) for g in groups]
    ssb = sum(len(g) * (m - gm) ** 2 for g, m in zip(groups, means)); ssw = sum((x - m) ** 2 for g, m in zip(groups, means) for x in g)
    dfb, dfw = k - 1, N - k; msb, msw = ssb / dfb, ssw / dfw; F = msb / msw
    return dict(gm=gm, means=means, ssb=ssb, ssw=ssw, sst=ssb + ssw, dfb=dfb, dfw=dfw, msb=msb, msw=msw, F=F,
                Fcrit=stats.f.ppf(0.95, dfb, dfw), p=stats.f.sf(F, dfb, dfw))
def tukey_hsd(groups, msw, dfw):
    q = stats.studentized_range.ppf(0.95, len(groups), dfw); n = len(groups[0])
    return q, q * math.sqrt(msw / n)

# ------------------------------------------------------------------ UNIT 6: dialog design
def petri_run(places, trans, m0, order):
    '''trans: name -> (inputs, outputs). Returns list of (marking, enabled, fired)'''
    m = dict(m0); log = []
    for t in order + [None]:
        en = [n for n, (i, o) in trans.items() if all(m[p] >= 1 for p in i)]
        log.append((tuple(m[p] for p in places), en, t))
        if t is None: break
        assert t in en, (t, en)
        for p in trans[t][0]: m[p] -= 1
        for p in trans[t][1]: m[p] += 1
    return log
def fsm_run(delta, start, inputs):
    s = start; path = [s]
    for a in inputs: s = delta[(s, a)]; path.append(s)
    return path

# ------------------------------------------------------------------ UNIT 7: Model Human Processor
TAU = {'P': (100, 50, 200), 'C': (70, 25, 170), 'M': (70, 30, 100)}
def mhp(nP, nC, nM):
    return tuple(nP * TAU['P'][i] + nC * TAU['C'][i] + nM * TAU['M'][i] for i in range(3))
def practice(T1, n, alpha=0.4): return T1 * n ** (-alpha)

# ------------------------------------------------------------------ the examples used in the video
SUS_R = [4, 2, 4, 1, 5, 2, 4, 2, 4, 3]
KLM_A = [('H', 1, 'hand to mouse'), ('M', 1, 'think: find the file'), ('P', 1, 'point to the file'), ('BB', 1, 'right-click'),
         ('M', 1, 'think: find Rename'), ('P', 1, 'point to Rename'), ('BB', 1, 'click'), ('H', 1, 'hand to keyboard'),
         ('M', 1, 'think: recall the name'), ('K', 5, 'type "final"'), ('K', 1, 'press Enter')]
KLM_B = [('M', 1, 'think: recall the shortcut'), ('K', 1, 'press F2'), ('M', 1, 'think: recall the name'), ('K', 5, 'type "final"'), ('K', 1, 'press Enter')]
FITTS = dict(a=50, b=150)
HICK = dict(a=200, b=150)
DIG = {('t', 'h'): .30, ('h', 'e'): .30, ('e', 't'): .10, ('t', 'e'): .10, ('e', 'h'): .05, ('h', 't'): .05, ('e', 'e'): .04, ('t', 't'): .03, ('h', 'h'): .03}
KB = dict(x=[0, 20, 40], W=20, a=50, b=150)
ANOVA_G = {'Layout A': [40, 42, 38, 41, 39], 'Layout B': [45, 47, 44, 46, 48], 'Layout C': [42, 44, 41, 43, 45]}
PN_P = ['NameEmpty', 'PwdEmpty', 'NameFilled', 'PwdFilled', 'LoggedIn']
PN_T = {'EnterName': (['NameEmpty'], ['NameFilled']), 'EnterPwd': (['PwdEmpty'], ['PwdFilled']), 'Submit': (['NameFilled', 'PwdFilled'], ['LoggedIn'])}
PN_M0 = {'NameEmpty': 1, 'PwdEmpty': 1, 'NameFilled': 0, 'PwdFilled': 0, 'LoggedIn': 0}
ATM = {('Idle', 'insert card'): 'AskPIN', ('AskPIN', 'correct PIN'): 'Menu', ('AskPIN', 'wrong PIN'): 'AskPIN', ('Menu', 'withdraw'): 'AskAmount',
       ('AskAmount', 'enter amount'): 'Dispense', ('Dispense', 'take cash + card'): 'Idle'}

if __name__ == '__main__':
    print('SUS', sus(SUS_R))
    for a, b in [('#777777', '#FFFFFF'), ('#767676', '#FFFFFF'), ('#000000', '#FFFFFF'), ('#FFFF00', '#FFFFFF'), ('#1E3A8A', '#FFFFFF')]: print('contrast', a, b, round(contrast(a, b), 2))
    print('KLM A', klm(KLM_A)); print('KLM B', klm(KLM_B))
    for D, W in [(256, 32), (256, 16), (512, 32), (128, 64)]: print('fitts', D, W, round(fitts_id(D, W), 3), round(fitts_mt(FITTS['a'], FITTS['b'], D, W), 1))
    for n in [2, 4, 8, 16, 64]: print('hick n', n, round(math.log2(n + 1), 3), round(hick_rt(HICK['a'], HICK['b'], n), 1))
    print('two levels of 8', round(2 * hick_rt(HICK['a'], HICK['b'], 8), 1))
    ps = [.5, .25, .125, .125]; H = hyman_H(ps); print('hyman H', round(H, 4), 'RT', round(HICK['a'] + HICK['b'] * H, 1), 'equal 4:', round(math.log2(5), 4), round(hick_rt(HICK['a'], HICK['b'], 4), 1))
    for lay in ['the', 'hte', 'teh']: print('keyboard', lay, keyboard_mt(lay, **{k: KB[k] for k in ('x', 'W')}, P=DIG, a=KB['a'], b=KB['b']))
    print('found', [round(found(n), 3) for n in range(1, 16)])
    print('latin3', latin(3), 'balanced4', balanced_latin(4))
    for k, g in ANOVA_G.items(): print(k, mean_sd(g))
    A = anova1(list(ANOVA_G.values())); print('anova', A)
    print('tukey', tukey_hsd(list(ANOVA_G.values()), A['msw'], A['dfw']))
    print('petri', petri_run(PN_P, PN_T, PN_M0, ['EnterPwd', 'EnterName', 'Submit']))
    print('fsm', fsm_run(ATM, 'Idle', ['insert card', 'wrong PIN', 'correct PIN', 'withdraw', 'enter amount', 'take cash + card']))
    print('statechart vs fsm', [(n, 2 ** n, 2 * n) for n in (2, 3, 4, 10)])
    for nm, c in [('simple', (1, 1, 1)), ('physical', (1, 2, 1)), ('name', (1, 3, 1)), ('class', (1, 4, 1))]: print('mhp', nm, mhp(*c))
    print('practice', [(n, round(practice(10, n), 2)) for n in (1, 10, 100, 1000)])
