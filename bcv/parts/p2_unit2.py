# ===================================================================================== CH 5: HASH FUNCTIONS
p = chapter(5, 'Unit two: cryptography for blockchain. Chapter five. Hash functions.')

p = page('Cryptographic Hash Functions', 5)
beat(p, '''A hash function takes any input, a word, a file, a whole block, and produces a fixed-size output called the hash, or digest. Think of it as a fingerprint of the data. Bitcoin uses SHA-256, which always gives two hundred fifty-six bits, written as sixty-four hexadecimal characters.''',
     T(0, '[h:Hash function]: any input -> [h:fixed-size] output (a "fingerprint" of the data)', size=34, color='black'),
     Flow(260, L(1) + 20, ['any data\n(text, file, block)', 'SHA-256', '256-bit hash\n(64 hex chars)'], w=380, h=100, gap=110, color='blue', size=30))
PROPS = [('Deterministic', 'same input -> always the same hash'), ('Fast', 'quick to compute'), ('Pre-image resistant', 'from the hash you cannot find the input (one-way)'),
         ('Second pre-image resistant', 'given x, cannot find another y with the same hash'), ('Collision resistant', 'cannot find ANY two inputs with the same hash'),
         ('Avalanche effect', 'change 1 bit of input -> about half the output bits change'), ('Puzzle friendly', 'no shortcut to find an input whose hash is below a target')]
beat(p, '''A cryptographic hash function must have these properties. Deterministic: same input, same hash. Fast to compute. Pre-image resistant: it's one-way, you can't go back from the hash to the input. Second pre-image resistant: given one input, you can't find another with the same hash. Collision resistant: you can't find any two inputs with the same hash. The avalanche effect: a tiny change in input completely changes the hash. And puzzle friendly: the only way to find an input with a hash below some target is trial and error. That last one is what makes mining work.''',
     Tab(180, L(4) - 10, [520, 1000], 52, [['Property', 'Meaning']] + [list(r) for r in PROPS], color='blue', size=28, fills={(7, 0): 'yellow'}),
     Stamp(1500, L(14) - 10, 'MOST ASKED', rot=-6))

p = page('SHA-256 & the Avalanche Effect: Numerical', 5)
ha, hb = sha(HASH_A), sha(HASH_B); nd = bits_diff(ha, hb)
beat(p, f'''Let's see real SHA-256 hashes. The hash of the text TechVibe24 begins nine four four a c seven one c, and continues for sixty-four hex characters in total. Now change just the last character, four, to five. The hash of TechVibe25 begins seven c six five a two oh c: completely different.''',
     T(0, 'SHA-256("TechVibe24") =', size=31, color='black'), M(220, L(1), ha[:32], 30, 'blue'), M(220, L(2), ha[32:], 30, 'blue'),
     T(3, 'SHA-256("TechVibe25") =', size=31, color='black'), M(220, L(4), hb[:32], 30, 'red'), M(220, L(5), hb[32:], 30, 'red'))
beat(p, f'''Count the bits that differ between the two hashes: {nd} out of two hundred fifty-six, about forty-seven percent. Close to half, exactly as the avalanche effect promises. So a hash reveals nothing about how close two inputs are. Even the empty string has a hash: e three b oh c four four two, and so on.''',
     T(7, f'Bits that differ: [h:{nd} of 256] ≈ {100 * nd / 256:.0f}%  ->  about half = [h:avalanche effect]', size=33, color='black'),
     T(8, f'Even the empty string: SHA-256("") = {sha("")[:16]}…', size=30, color='black'))
beat(p, '''How hard is it to find a collision? Because of the birthday paradox, you'd need about two to the power one twenty-eight tries, which is three point four times ten to the thirty-eight. Even if every computer on Earth worked together for billions of years, they wouldn't get there. Ethereum uses a different hash, Keccak-256, and Bitcoin addresses also use RIPEMD-160.''',
     T(9, 'Collision by brute force: about [h:2¹²⁸ ≈ 3.4 × 10³⁸] tries (birthday paradox) -> impossible in practice', size=30, color='black'),
     Tab(180, L(10) - 4, [440, 1080], 48, [['Hash', 'Used in'], ['SHA-256 (twice)', 'Bitcoin blocks, mining, transaction IDs'], ['Keccak-256', 'Ethereum addresses, function selectors, state'],
                                          ['RIPEMD-160', 'Bitcoin addresses (after SHA-256)']], color='blue', size=28),
     Stamp(1550, L(3), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 6: MERKLE TREES
p = chapter(6)

p = page('Build a Merkle Tree: Numerical', 6)
LV = merkle_levels(TXS)
XS = [300, 680, 1060, 1440]
beat(p, f'''A Merkle tree, invented by Ralph Merkle, summarises many transactions in one hash, the Merkle root, which goes into the block header. Step one: hash each transaction. Here are four transactions. Using SHA-256, their hashes, the leaves, begin seven c one three, c five b one, two c e six, and a f two d.''',
     T(0, '[h:Merkle tree]: hash pairs of hashes upward until one [h:Merkle root] remains', size=34, color='black'),
     *[x for i, t in enumerate(TXS) for x in (Box(XS[i] - 150, 800, 300, 64, t, 'black', size=24), Arr(XS[i], 796, XS[i], 726, 'grey'),
                                               Box(XS[i] - 130, 660, 260, 64, f'H{i + 1} = {H(LV[0][i])}', 'blue', size=26, fill='sky'))])
beat(p, f'''Step two: join each pair of hashes and hash again. H one two is the hash of H one followed by H two: it begins eight one three eight. H three four begins one nine five two. Step three: hash those two together. The Merkle root begins five seven four four. If any transaction changes, even by one letter, the root changes completely.''',
     *[x for j in range(2) for x in (Box((XS[2 * j] + XS[2 * j + 1]) / 2 - 150, 480, 300, 64, f'H{2 * j + 1}{2 * j + 2} = {H(LV[1][j])}', 'blue', size=26, fill='sky'),
                                      Arr(XS[2 * j], 656, (XS[2 * j] + XS[2 * j + 1]) / 2 - 40, 548, 'grey'), Arr(XS[2 * j + 1], 656, (XS[2 * j] + XS[2 * j + 1]) / 2 + 40, 548, 'grey'))],
     Box(870 - 190, 300, 380, 70, f'ROOT = {H(LV[2][0])}', 'red', size=30, fill='pink'),
     Arr(490, 476, 820, 374, 'grey'), Arr(1250, 476, 920, 374, 'grey'),
     T(0, 'H12 = SHA-256(H1 + H2)', x=1300, y=360, size=26, color='black'),
     Stamp(180, L(2), 'NUMERICAL', rot=-6))
beat(p, f'''One rule to remember: if there's an odd number of hashes at a level, Bitcoin copies the last one to make a pair. With just the first three transactions, H three is paired with itself, and the root becomes five two four two.''',
     T(14, f'Odd count: duplicate the last hash.  With 3 transactions: H3 pairs with H3 -> root = {H(merkle_levels(TXS[:3])[-1][0])}', size=29, color='green'))

p = page('Merkle Proof: Numerical', 6)
pr = merkle_proof(LV, 2); ok = verify_proof(TXS[2], pr, LV[-1][0]); d, sz = merkle_proof_size(10 ** 6)
beat(p, f'''Why use a tree, and not just hash everything together? Because of Merkle proofs. A light wallet on your phone wants to know: is transaction three, Carol to Dan, really in this block? It doesn't download all the transactions. It asks for just two hashes: the sibling H four, and H one two.''',
     T(0, 'Prove that tx 3 ("Carol->Dan:1") is in the block, [h:without downloading all transactions]', size=33, color='black'),
     T(1, f'Proof = sibling hashes on the path:  H4 = {H(pr[0][1])} (right),  H12 = {H(pr[1][1])} (left)', size=30, color='blue'))
beat(p, f'''Now it computes: H three from the transaction, then H three four from H three and H four, then the root from H one two and H three four. If the result equals the Merkle root in the block header, which it does, five seven four four, the transaction is proved to be inside. True.''',
     T(3, '1.  H3 = SHA-256(tx 3)', x=220, size=31, color='black'), T(4, '2.  H34 = SHA-256(H3 + H4)', x=220, size=31, color='black'),
     T(5, f'3.  root = SHA-256(H12 + H34) = {H(LV[-1][0])}   =   root in header?   [h:{ok}]', x=220, size=31, color='black'))
beat(p, f'''The proof grows only with the log base two of the number of transactions. For a block with a million transactions, a proof needs just {d} hashes: {d} times thirty-two bytes is {sz} bytes, instead of downloading everything. This is simplified payment verification, S P V, described in the Bitcoin whitepaper. Ethereum uses a related structure, the Merkle Patricia trie, to store all account balances and contract data.''',
     T(7, f'Proof size = ⌈log₂ n⌉ hashes.   n = 1,000,000 -> [h:{d} hashes × 32 bytes = {sz} bytes]', size=33, color='black'),
     T(8, '-> [h:SPV] (simplified payment verification): light wallets keep only 80-byte headers', size=31),
     T(9, f'    headers for a whole year: 80 B × 144 blocks/day × 365 ≈ {spv_headers_per_year() / 1e6:.1f} MB', size=29, color='green'),
     T(11, 'Ethereum: [h:Merkle Patricia trie] for the state (balances, contract storage), transactions, receipts', size=30, color='black'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 7: PUBLIC-KEY CRYPTO & RSA
p = chapter(7)

p = page('Symmetric vs Asymmetric Cryptography', 7)
beat(p, '''In symmetric cryptography, the same secret key locks and unlocks: like AES. It's fast, but both sides must somehow share the key first. In asymmetric, or public-key, cryptography, each person has a pair: a private key they keep secret, and a public key they share with everyone. What one key locks, only the other can unlock.''',
     Tab(180, 236, [380, 560, 600], 62, [['', 'Symmetric', 'Asymmetric (public-key)'], ['Keys', 'one shared secret key', 'private key + public key'], ['Speed', 'fast', 'slower'],
                                         ['Problem', 'how to share the key safely?', 'no secret sharing needed'], ['Examples', 'AES, DES', 'RSA, ECC (ECDSA)'], ['In blockchain', 'encrypting data, wallets', '[h:signatures, addresses]']],
         color='blue', size=30))
beat(p, '''Blockchains use public-key cryptography mainly for digital signatures, not for hiding data. Your private key signs your transactions; everyone can check the signature with your public key. Your address comes from your public key. Whoever has the private key owns the coins: that's why it must never be shared.''',
     T(8, 'Blockchain uses public-key crypto for [h:digital signatures]:', size=33, color='black'),
     T(9, 'private key [r:signs] a transaction  ->  anyone [g:verifies] with the public key', x=220, size=31),
     T(10, 'address comes from the public key;  [r:whoever has the private key owns the coins]', x=220, size=31),
     Stamp(1500, L(12), 'COMPARE', rot=-6))

p = page('RSA: Numerical', 7)
R = rsa()
beat(p, f'''R S A, from 1977, by Rivest, Shamir and Adleman, is the classic public-key system. Its security rests on the fact that multiplying two primes is easy, but factoring the result is very hard. Let's do the textbook example. Pick primes p equals sixty-one and q equals fifty-three. n is their product: three thousand two hundred thirty-three. Phi of n is p minus one times q minus one: sixty times fifty-two, three thousand one hundred twenty.''',
     T(0, '[h:RSA] (1977): easy to multiply primes, [h:hard to factor] the product', size=34, color='black'),
     T(1, f'1. p = 61, q = 53  ->  n = p·q = [h:{R["n"]}]', x=220, size=32, color='black'),
     T(2, f'2. φ(n) = (p-1)(q-1) = 60 × 52 = [h:{R["phi"]}]', x=220, size=32, color='black'))
beat(p, f'''Choose a public exponent e equals seventeen, which shares no factor with three thousand one hundred twenty. The private exponent d is the inverse of e, mod phi: d equals two thousand seven hundred fifty-three, because seventeen times two thousand seven hundred fifty-three is forty-six thousand eight hundred one, which is one more than fifteen times three thousand one hundred twenty. The public key is e and n; the private key is d.''',
     T(3, f'3. e = 17 (gcd(17, 3120) = 1)', x=220, size=32, color='black'),
     T(4, f'4. d = e⁻¹ mod φ = [h:{R["d"]}]   check: 17 × 2753 = 46801 = 15 × 3120 + 1 ✓', x=220, size=32, color='black'),
     T(5, 'Public key (e, n) = (17, 3233).   Private key d = 2753', x=220, size=32, color='red'))
beat(p, f'''Encrypt the message m equals sixty-five: c equals m to the e, mod n: sixty-five to the seventeen, mod three thousand two hundred thirty-three, which is two thousand seven hundred ninety. Decrypt: c to the d, mod n, gives back sixty-five. And for a signature, we do it the other way round: sign the message hash, say one twenty-three, with the private key: one twenty-three to the d gives two thousand seven hundred forty-six. Anyone verifies with the public key: two thousand seven hundred forty-six to the seventeen gives back one twenty-three. Valid.''',
     T(7, f'Encrypt:  c = mᵉ mod n = 65¹⁷ mod 3233 = [h:{R["c"]}]        Decrypt:  cᵈ mod n = 2790²⁷⁵³ mod 3233 = [h:{R["back"]}] ✓', size=30, color='black'),
     T(9, f'Sign hash h = {R["hm"]}:  s = hᵈ mod n = [h:{R["sig"]}]        Verify:  sᵉ mod n = 2746¹⁷ mod 3233 = [h:{R["ver"]}] = h ✓', size=30, color='black'),
     T(11, 'Real RSA uses 2048-bit or larger n.  Blockchains prefer ECC: much smaller keys for the same security.', size=30, color='green'),
     Stamp(1550, L(13), 'NUMERICAL', rot=-6))

p = page('Digital Signatures', 7)
beat(p, '''A digital signature proves three things. Authentication: the message came from the owner of the private key. Integrity: the message wasn't changed. And non-repudiation: the signer can't later deny signing. Here's how it works. The sender hashes the message, then signs the hash with their private key. They send the message and the signature.''',
     T(0, 'Signature gives: [h:authentication] · [h:integrity] · [h:non-repudiation]', size=34, color='black'),
     Flow(200, L(2), ['message', 'hash', 'sign with\nPRIVATE key', 'signature'], w=300, h=90, gap=80, color='red', size=28),
     T(0, 'sender', x=1665, y=L(2) + 56, size=30, color='red'))
beat(p, '''The receiver hashes the message again, and uses the sender's public key to check the signature against that hash. If they match, the signature is valid. If even one letter of the message changed, the hash changes, and verification fails. In Bitcoin and Ethereum, every transaction carries such a signature, made with ECDSA, which we'll see in chapter nine.''',
     Flow(200, L(5), ['message +\nsignature', 'hash again', 'verify with\nPUBLIC key', 'valid / invalid'], w=300, h=90, gap=80, color='green', size=28),
     T(0, 'receiver', x=1665, y=L(5) + 56, size=30, color='green'),
     T(9, 'One letter changed -> different hash -> [r:verification fails]', size=32, color='black'),
     T(10, 'Every blockchain transaction is signed (ECDSA in Bitcoin and Ethereum; Schnorr in Bitcoin Taproot)', size=30),
     Stamp(1500, L(12), 'DIAGRAM', rot=-6))

# ===================================================================================== CH 8: ECC
p = chapter(8)

p = page('Elliptic Curves', 8)
EM = ec_multiples()
PG, pcx, pcy = PixGrid(1250, 250, 24, (0, 16), (0, 16), pix=[pt for _, pt in EM], fill='sky', every=4)
beat(p, '''Bitcoin and Ethereum use elliptic curve cryptography, E C C. An elliptic curve is the set of points satisfying y squared equals x cubed plus a x plus b. In cryptography, we use it over a finite field: all arithmetic is done mod a prime p, so the points are a scattered set of whole-number pairs, like the blue squares here. Let's use a small textbook curve: y squared equals x cubed plus two x plus two, mod seventeen.''',
     T(0, '[h:Elliptic curve]:  y² = x³ + ax + b   (mod p)', size=36, color='black'),
     T(1, 'Toy curve:  [h:y² = x³ + 2x + 2  (mod 17)],   G = (5, 1)', size=32, color='blue'),
     *PG, T(0, 'the 18 points of the toy curve', x=1250, y=712, size=24, color='blue'))
beat(p, '''Check that G equals five comma one is on the curve: the left side is one squared, one. The right side is one twenty-five plus ten plus two, one thirty-seven, which mod seventeen is one. Equal. So G is on the curve. Points on the curve can be added with a special rule, and the key operation is multiplying a point by a number: k G means G added to itself k times.''',
     T(3, 'Check G = (5, 1) is on the curve:', size=31, color='black'),
     T(4, 'left:   y² = 1² = 1', x=220, size=30, color='black'),
     T(5, 'right:  5³ + 2·5 + 2 = 137 = 8 × 17 + 1 ≡ [h:1]   ✓', x=220, size=30, color='black'),
     T(7, '[h:P + Q] (addition) and [h:2P] (doubling)', size=31, color='black'),
     T(8, 'have formulas (next page);  [h:kG] = G + G + ... (k times)', size=31, color='black'))
beat(p, f'''Adding G again and again gives all the points: two G is six comma three, three G is ten comma six, and so on, until nineteen G is the point at infinity, which acts like zero. So this group has order nineteen.''',
     Tab(180, L(10) - 30, [100] + [116] * 9, 46, [['k'] + [str(k) for k, _ in EM[:9]], ['kG'] + [f'{p_[0]},{p_[1]}' for _, p_ in EM[:9]]], color='black', size=23),
     Tab(180, L(12) - 18, [100] + [116] * 9, 46, [['k'] + [str(k) for k, _ in EM[9:]], ['kG'] + [f'{p_[0]},{p_[1]}' for _, p_ in EM[9:]]], color='black', size=23),
     T(0, '19G = O (point at infinity)', x=1390, y=L(11) + 20, size=29, color='red'), T(0, '->  order n = [h:19]', x=1390, y=L(12) + 20, size=29, color='red'))

p = page('Point Doubling & Addition: Numerical', 8)
num, den, deninv, lam, x3, y3 = double_steps()
beat(p, f'''Let's compute two G by hand. For doubling, the slope lambda is three x squared plus a, over two y. With x equals five and y equals one: three times twenty-five plus two is seventy-seven, over two. Mod seventeen, seventy-seven is nine. Division means multiplying by the inverse: the inverse of two mod seventeen is nine, because two times nine is eighteen, which is one mod seventeen. So lambda is nine times nine, eighty-one, which mod seventeen is thirteen.''',
     T(0, 'Doubling:  [h:λ = (3x² + a) / (2y)],   x₃ = λ² - 2x,   y₃ = λ(x - x₃) - y   (all mod 17)', size=31, color='black'),
     T(2, f'λ = (3·25 + 2) / (2·1) = 77 / 2;   77 mod 17 = 9;   2⁻¹ mod 17 = {deninv} (2 × 9 = 18 ≡ 1)', x=220, size=30, color='black'),
     T(3, f'λ = 9 × 9 = 81 ≡ [h:{lam}] (mod 17)', x=220, size=30, color='black'))
beat(p, f'''Then x three is lambda squared minus two x: one sixty-nine minus ten, one fifty-nine, which is six mod seventeen. And y three is lambda times x minus x three, minus y: thirteen times minus one, minus one, which is minus fourteen, or three mod seventeen. So two G is six comma three.''',
     T(5, f'x₃ = 13² - 2·5 = 169 - 10 = 159 ≡ [h:{x3}]', x=220, size=30, color='black'),
     T(6, f'y₃ = 13(5 - 6) - 1 = -14 ≡ [h:{y3}]        ->  2G = ({x3}, {y3}) ✓', x=220, size=30, color='black'))
beat(p, '''Now add G and two G to get three G. For two different points, lambda is the change in y over the change in x: three minus one, over six minus five: two. x three is lambda squared minus both x values: four minus five minus six, minus seven, which is ten mod seventeen. y three is two times five minus ten, minus one: minus eleven, which is six. So three G is ten comma six, matching our table.''',
     T(8, 'Addition (P ≠ Q):  [h:λ = (y₂ - y₁) / (x₂ - x₁)],   x₃ = λ² - x₁ - x₂,   y₃ = λ(x₁ - x₃) - y₁', size=31, color='black'),
     T(9, 'G + 2G:  λ = (3 - 1)/(6 - 5) = 2;   x₃ = 4 - 5 - 6 = -7 ≡ 10;   y₃ = 2(5 - 10) - 1 = -11 ≡ 6', x=220, size=30, color='black'),
     T(10, '->  3G = [h:(10, 6)] ✓', x=220, size=32, color='black'),
     Stamp(1500, L(12), 'NUMERICAL', rot=-6))

p = page('Keys on a Curve & secp256k1', 8)
beat(p, '''Here's the whole idea of E C C keys. Your private key is a random number d. Your public key is the point Q equals d times G. Computing Q from d is fast, even for huge numbers. But going back, finding d from Q, is the elliptic curve discrete logarithm problem, and nobody knows how to do it efficiently. On our toy curve, if d is seven, Q is seven G, which is zero comma six.''',
     Box(180, L(0) - 10, 1500, 90, None, 'red', fill='pink'),
     T(0, '[k:private key d (a number)  ->  public key Q = d · G (a point)]', x=210, y=L(0) + 30, size=34, color='black'),
     T(2, 'd -> Q: [g:fast].   Q -> d: [r:the discrete logarithm problem] (infeasible for big numbers)', size=31, color='black'),
     T(3, f'Toy example: d = 7  ->  Q = 7G = [h:{ec_mul(7, EC["G"])}]', size=32, color='blue'))
beat(p, '''Bitcoin and Ethereum use a curve called secp256k1: y squared equals x cubed plus seven, over a prime close to two to the two fifty-six. The private key is a two hundred fifty-six bit number, and there are about one point one six times ten to the seventy-seven possible keys. A two fifty-six bit E C C key is about as strong as a three thousand seventy-two bit R S A key, which is why blockchains prefer E C C: shorter keys, smaller signatures, faster.''',
     T(5, '[h:secp256k1]:  y² = x³ + 7  (mod p),   p = 2²⁵⁶ - 2³² - 977', size=33, color='black'),
     T(6, 'private key: a 256-bit number;   about 1.16 × 10⁷⁷ possible keys', x=220, size=31),
     Tab(180, L(8), [520, 500, 500], 58, [['Security level', 'ECC key', 'RSA key'], ['128-bit', '256 bits', '3072 bits'], ['Signature size', '≈ 64-72 bytes', '384 bytes']], color='blue', size=30),
     T(12, 'ECC: shorter keys, smaller signatures, faster  ->  ideal for blockchains', size=32, color='green'))

# ===================================================================================== CH 9: ECDSA, KEYS & ADDRESSES
p = chapter(9, 'Chapter nine. E C D S A, keys and addresses.')

p = page('ECDSA Signing: Numerical', 9)
E = ecdsa_toy()
beat(p, f'''E C D S A is the elliptic curve digital signature algorithm. Let's sign on our toy curve, where the order n is nineteen. The private key d is seven, so the public key Q is zero comma six. The message hash z is ten. Step one: pick a random secret number k; let's say three. Step two: compute R equals k G, which is three G, ten comma six. r is its x-coordinate mod n: ten.''',
     T(0, f'Toy ECDSA: curve mod 17, G = (5, 1), n = {E["n"]};   private d = 7, public Q = {E["Q"]};   hash z = {ECDSA["z"]}', size=30, color='black'),
     T(1, 'SIGN', size=34, font='bold', color='red'),
     T(2, f'1. random k = {ECDSA["k"]}', x=220, size=31, color='black'),
     T(3, f'2. R = kG = 3G = {E["R"]}  ->  r = x mod n = [h:{E["r"]}]', x=220, size=31, color='black'))
beat(p, f'''Step three: s equals k inverse, times z plus r d, all mod n. The inverse of three mod nineteen is thirteen, because three times thirteen is thirty-nine, which is one more than thirty-eight. z plus r d is ten plus seventy, eighty, which is four mod nineteen. Thirteen times four is fifty-two, which is fourteen mod nineteen. The signature is the pair r comma s: ten comma fourteen.''',
     T(4, f'3. s = k⁻¹ (z + r·d) mod n;   k⁻¹ = 3⁻¹ mod 19 = {E["kinv"]} (3 × 13 = 39 ≡ 1)', x=220, size=31, color='black'),
     T(5, f'   z + r·d = 10 + 10 × 7 = 80 ≡ 4;   s = 13 × 4 = 52 ≡ [h:{E["s"]}]', x=220, size=31, color='black'),
     T(6, f'Signature = (r, s) = [h:({E["r"]}, {E["s"]})]', x=220, size=33, color='red'))
beat(p, f'''Verify, using only the public key. w is s inverse: the inverse of fourteen mod nineteen is fifteen. u one is z w: one fifty, which is seventeen mod nineteen. u two is r w: also seventeen. Compute u one G plus u two Q: seventeen G plus seventeen times seven G, that's one hundred thirty-six G, and one thirty-six mod nineteen is three, so it's three G: ten comma six. Its x-coordinate, ten, equals r. The signature is valid.''',
     T(8, 'VERIFY (public key only)', size=34, font='bold', color='green'),
     T(9, f'w = s⁻¹ mod n = 14⁻¹ = {E["w"]};   u₁ = z·w = 150 ≡ {E["u1"]};   u₂ = r·w = 150 ≡ {E["u2"]}', x=220, size=31, color='black'),
     T(10, f'u₁G + u₂Q = 17G + 17(7G) = 136G = 3G (136 mod 19 = 3) = {E["X"]}', x=220, size=31, color='black'),
     T(11, f'x = 10 = r  ->  [h:VALID] ✓', x=220, size=33, color='black'),
     T(13, '[r:Never reuse k]: two signatures with the same k reveal the private key (Sony PS3 hack, 2010)', size=29, color='red'),
     Stamp(1550, L(1), 'NUMERICAL', rot=-6))

p = page('From Keys to Addresses', 9)
beat(p, '''How do you get an address from a key? In Bitcoin: start with the private key, compute the public key on secp256k1, hash it with SHA-256, then with RIPEMD-160, which gives twenty bytes. Add a version byte and a checksum, and encode it in Base58Check. Old addresses start with one; newer SegWit addresses use Bech32 and start with b c one.''',
     T(0, 'Bitcoin:', size=34, font='bold', color='red'),
     Flow(200, L(1), ['private key', 'public key\n(secp256k1)', 'SHA-256 then\nRIPEMD-160', 'Base58Check\n("1...") / Bech32\n("bc1...")'], w=320, h=110, gap=70, color='red', size=26))
beat(p, '''In Ethereum: compute the public key, sixty-four bytes, hash it with Keccak-256, and keep the last twenty bytes. Write them as hex with zero x in front: forty hex characters. Mixed upper and lower case letters are a checksum, called E I P fifty-five, which catches typing mistakes.''',
     T(5, 'Ethereum:', size=34, font='bold', color='blue'),
     Flow(200, L(6), ['private key', 'public key\n(64 bytes)', 'Keccak-256', 'last 20 bytes\n-> 0x + 40 hex'], w=320, h=100, gap=70, color='blue', size=26),
     T(10, 'Mixed case letters = [h:EIP-55 checksum] (catches typos)', size=32, color='black'),
     Stamp(1500, L(12), 'DIAGRAM', rot=-6))

p = page('A Real Ethereum Address: Numerical', 9)
Pp, hh, addr = eth_address(1)
beat(p, f'''Let's compute a real address, with real secp256k1 and real Keccak-256, which I coded from scratch. Take the simplest possible private key: the number one. Then the public key is one times G: just the generator point itself, whose x-coordinate begins seven nine b e six six seven e.''',
     T(0, 'Private key d = [h:1]  (never use this! everyone knows it)', size=34, color='black'),
     T(1, f'Public key = 1 · G:   x = {hex(Pp[0])[:26]}…', size=29, color='blue'),
     T(2, f'                                y = {hex(Pp[1])[:26]}…', size=29, color='blue'))
beat(p, f'''Hash the sixty-four bytes of x and y with Keccak-256. Keep the last forty hex characters. With the E I P fifty-five capitals, the address is zero x seven E five F four five five two, and so on, ending in five B d f. This is a famous address: thousands of people have sent coins to it by mistake, and bots empty it instantly, because the private key is known to everyone. Lesson: your private key must be truly random, and secret.''',
     T(4, f'Keccak-256(x‖y) = …{hh[-40:]}', size=29, color='black'),
     T(5, 'keep the last 20 bytes (40 hex characters), add EIP-55 capitals:', size=30, color='black'),
     T(7, f'[h:{addr}]', x=260, size=38, color='red'),
     T(9, 'A famous address: coins sent to it are taken instantly by bots (the key is public!)', size=30, color='black'),
     T(10, 'Lesson: a private key must be [h:truly random] and [h:secret]', size=33, color='green'),
     T(12, f'Bonus: Keccak-256("transfer(address,uint256)") starts {selector("transfer(address,uint256)")[2:]}  ->  the function selector (ch 18)', size=28, color='blue'),
     Stamp(1550, L(1), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 10: ZERO-KNOWLEDGE PROOFS
p = chapter(10)

p = page('Zero-Knowledge Proofs', 10)
beat(p, '''A zero-knowledge proof lets you prove that a statement is true without revealing anything else. For example, prove you're over eighteen without showing your date of birth, or prove you know a password without sending it. The classic story is the Ali Baba cave: a ring-shaped cave with a magic door at the back. Peggy says she knows the secret word that opens the door. Victor waits outside.''',
     T(0, '[h:Zero-knowledge proof]: prove a statement is true, [h:reveal nothing else]', size=34, color='black'),
     Ell(300, 320, 460, 400, None, 'grey'), Ell(400, 420, 260, 200, None, 'grey'), Box(512, 622, 36, 96, None, 'red', fill='pink'),
     T(0, 'A', x=330, y=520, size=34, color='blue'), T(0, 'B', x=700, y=520, size=34, color='blue'), T(0, 'magic door', x=470, y=752, size=26, color='red'),
     T(0, 'entrance', x=480, y=304, size=26, color='black'))
beat(p, f'''Peggy walks in and takes path A or B, out of sight. Victor then shouts which path she must come out of. If she knows the word, she can always come out the right way, through the door if needed. If she doesn't, she can only succeed by luck, half the time. Repeat twenty times: a cheater would fool Victor with probability one half to the power twenty: less than one in a million. And Victor learns nothing about the word.''',
     T(3, 'Victor shouts "come out of A" or "B".  Knows the word: always succeeds.', x=880, size=28, color='black'),
     T(4, 'Cheater: right only by luck, 1/2 per round.', x=900, size=29, color='black'),
     T(6, f'20 rounds: (1/2)²⁰ = 1 / {2 ** 20:,}', x=900, size=31, color='black'), T(7, f'≈ [h:9.5 × 10⁻⁷]  (less than 1 in a million)', x=900, size=31, color='black'),
     T(11, 'Three properties: [h:completeness] (truth convinces) · [h:soundness] (lies fail) · [h:zero-knowledge] (nothing leaks)', size=29, color='black'),
     Stamp(1500, L(13), 'NUMERICAL', rot=-6))

p = page('zk-SNARKs, zk-STARKs and Uses', 10)
beat(p, '''Blockchains use non-interactive proofs: one short proof that anyone can check, with no back-and-forth. There are two main families. zk-SNARKs give very small proofs that are fast to verify, but most need a one-time trusted setup. zk-STARKs need no trusted setup, rely only on hash functions, so they're believed to resist quantum computers, but their proofs are larger.''',
     Tab(180, 236, [380, 570, 570], 62, [['', 'zk-SNARK', 'zk-STARK'], ['Proof size', 'very small (hundreds of bytes)', 'larger (tens of kilobytes)'], ['Trusted setup', 'usually needed', '[h:not needed] (transparent)'],
                                         ['Based on', 'elliptic curves (pairings)', 'hash functions'], ['Quantum-safe?', 'no', 'believed yes'], ['Used by', 'Zcash, many zk-rollups', 'StarkNet']], color='blue', size=29))
beat(p, '''Where are they used? Privacy coins like Zcash hide the sender, receiver and amount, yet the network can still check that no money was created. zk-rollups bundle thousands of transactions off-chain and post one proof on Ethereum, which we'll see in chapter twenty-six. And digital identity: prove a fact about yourself without revealing the document.''',
     *Bul(8, '[h:Privacy]: Zcash hides sender, receiver, amount, yet proves no coins were created', size=30),
     *Bul(9, '[h:Scaling]: zk-rollups prove thousands of off-chain transactions with one proof (ch 26)', size=30),
     *Bul(10, '[h:Identity]: prove "age ≥ 18" or "is a citizen" without showing the document', size=30),
     Stamp(1500, L(12), 'COMPARE', rot=-6))
