# ===================================================================================== CH 11: BITCOIN TRANSACTIONS & UTXO
p = chapter(11, 'Unit three: Bitcoin and consensus. Chapter eleven. Bitcoin transactions and the U T X O model.')

p = page('Inputs, Outputs and Change: Numerical', 11)
ins, pay, fee = UTXO['inputs'], UTXO['pay'], UTXO['fee']; tot = sum(ins); chg = round(tot - pay - fee, 6)
beat(p, '''Bitcoin has no accounts and no balances stored anywhere. Instead, it uses unspent transaction outputs, U T X Os. Think of them as cash notes in your wallet. Alice owns two notes: one of zero point five Bitcoin, and one of zero point three. Her balance is simply the sum of her U T X Os: zero point eight.''',
     T(0, '[h:UTXO] = unspent transaction output: like a [h:cash note] you own', size=34, color='black'),
     Box(180, 330, 380, 80, 'UTXO 1: 0.5 BTC (Alice)', 'blue', size=28, fill='sky'), Box(180, 450, 380, 80, 'UTXO 2: 0.3 BTC (Alice)', 'blue', size=28, fill='sky'),
     T(0, 'balance = sum of your UTXOs = 0.8 BTC', x=180, y=580, size=28, color='blue'))
beat(p, f'''Alice wants to pay Bob zero point seven Bitcoin. Like cash, notes must be spent completely. So her transaction takes both U T X Os as inputs, a total of zero point eight. It creates two new outputs: zero point seven to Bob, and the change back to herself. She leaves a fee of zero point zero zero five for the miner. So the change is zero point eight minus zero point seven minus zero point zero zero five: zero point zero nine five Bitcoin.''',
     Box(760, 360, 300, 140, 'Transaction\n(signed by Alice)', 'black', size=28),
     Arr(564, 370, 756, 410, 'grey'), Arr(564, 490, 756, 450, 'grey'),
     Box(1260, 300, 420, 76, f'Bob: {pay} BTC', 'green', size=28, fill='green'), Box(1260, 410, 420, 76, f'Alice (change): {chg} BTC', 'green', size=28, fill='green'),
     Box(1260, 520, 420, 76, f'fee {fee} BTC -> miner', 'red', size=28),
     Arr(1064, 400, 1256, 338, 'grey'), Arr(1064, 430, 1256, 448, 'grey'), Arr(1064, 470, 1256, 556, 'grey'),
     T(10, f'Inputs: {ins[0]} + {ins[1]} = {tot} BTC (spent completely, like cash)', size=31, color='black'),
     T(11, f'Change = {tot} - {pay} - {fee} = [h:{chg} BTC]', size=32, color='black'),
     T(12, f'Fee = inputs - outputs = {tot} - {pay + chg:.3f} = [h:{fee} BTC]  (no fee field! it is the difference)', size=31, color='black'),
     Stamp(1550, L(14) - 10, 'NUMERICAL', rot=-6))
beat(p, '''Two exam points. First, there's no fee field: the fee is whatever is left over, inputs minus outputs. Second, the old U T X Os are now spent, and the two new outputs become fresh U T X Os. Every node keeps the set of all unspent outputs, the U T X O set, so checking a double spend is easy: is this input still unspent?''',
     T(13, 'Spent UTXOs disappear; new outputs become new UTXOs.  Nodes keep the [h:UTXO set] -> easy double-spend check', size=29, color='green'))

p = page('Transaction Life Cycle & Coinbase', 11)
beat(p, '''Here's the life of a transaction. Alice's wallet creates it and signs it with her private key. It's broadcast to the peer-to-peer network. Each node checks it: valid signatures, inputs unspent, outputs not more than inputs. Valid transactions wait in the mempool, the waiting room. A miner picks it, usually by highest fee per byte, and puts it in a block. Each new block on top adds one confirmation. Six confirmations, about one hour, is the traditional rule for large payments.''',
     Flow(180, L(1), ['create', 'sign', 'broadcast', 'mempool\n(waiting room)', 'in a block', 'confirmations'], w=220, h=100, gap=44, color='blue', size=27),
     T(5, 'Nodes check: signatures valid · inputs unspent · outputs ≤ inputs', size=31, color='black'),
     T(6, 'Miners pick high [h:fee per byte] first;  6 confirmations ≈ 1 hour (for large payments)', size=31, color='black'))
beat(p, '''The first transaction in every block is special: the coinbase transaction. It has no inputs. It creates new Bitcoin out of nothing, the block subsidy, plus all the fees in the block, and pays them to the miner. This is the only way new Bitcoin is created. Coinbase outputs can only be spent after one hundred more blocks.''',
     Box(180, L(8) - 42, 1540, 180, None, 'red', fill='pink'),
     T(8, '[k:Coinbase transaction] = the first transaction in every block', x=210, size=32, color='black'),
     T(9, 'no inputs · creates [h:new coins] (block subsidy) + collects all the fees -> pays the miner', x=210, size=30, color='black'),
     T(10, 'the only way new Bitcoin is created;  spendable only after 100 more blocks', x=210, size=30, color='black'),
     Stamp(1500, L(13), 'DEFINE', rot=-6))

p = page('Bitcoin Script: Locking and Unlocking', 11)
STK = [('push <sig>', '<sig>'), ('push <pubKey>', '<sig> <pubKey>'), ('OP_DUP', '<sig> <pubKey> <pubKey>'), ('OP_HASH160', '<sig> <pubKey> <hash>'),
       ('push <pubKeyHash>', '<sig> <pubKey> <hash> <pubKeyHash>'), ('OP_EQUALVERIFY', '<sig> <pubKey>   (stops if hashes differ)'), ('OP_CHECKSIG', '[g:TRUE] -> coins unlocked')]
beat(p, '''How does Bitcoin know Bob is allowed to spend his output? Each output carries a small program, a locking script. Bitcoin Script is a simple stack language, and it's deliberately not Turing complete: it has no loops. The most common type is pay to public key hash, P 2 P K H. The lock says: show a public key whose hash matches this one, and a valid signature from it.''',
     T(0, '[h:Bitcoin Script]: a small stack language, [h:not Turing-complete] (no loops)', size=34, color='black'),
     Card(L(1) - 4, ['Locking script (scriptPubKey):    OP_DUP OP_HASH160 <pubKeyHash> OP_EQUALVERIFY OP_CHECKSIG',
                     'Unlocking script (scriptSig):    <sig> <pubKey>'], 'P2PKH (pay to public key hash)', size=27, gap=44))
beat(p, '''To spend it, Bob provides the unlocking script: his signature and his public key. The two scripts run together on a stack. Push the signature, push the public key. Op-dup copies the key. Op-hash-one-sixty hashes the copy. Push the expected hash from the lock. Op-equal-verify checks that the two hashes match, and stops if not. Finally, op-check-sig checks the signature against the public key. If it's valid, the result is true, and the coins are unlocked.''',
     Tab(180, L(5) - 10, [80, 380, 1080], 50, [['#', 'Operation', 'Stack (top on the right)']] + [[i + 1, a, b] for i, (a, b) in enumerate(STK)], color='blue', size=27,
         fills={(7, 1): 'yellow', (7, 2): 'yellow'}),
     Stamp(1550, L(14) - 6, 'DRAW THIS', rot=-6))

p = page('Transaction Types & UTXO vs Account Model', 11)
beat(p, '''There are several standard script types. Pay to public key hash, the classic, with addresses starting with one. Pay to script hash, with addresses starting with three, used for multisig, like two of three keys must sign. SegWit, from 2017, moved signatures to a separate witness area, fixing transaction malleability, with addresses starting b c one q. And Taproot, from 2021, added Schnorr signatures and privacy for complex scripts: b c one p.''',
     Tab(180, 236, [360, 300, 880], 56, [['Type', 'Address starts', 'Notes'], ['P2PKH', '1...', 'classic: pay to a public key hash'], ['P2SH', '3...', 'pay to a script hash, e.g. 2-of-3 multisig'],
                                         ['P2WPKH (SegWit, 2017)', 'bc1q...', 'signatures in a separate witness; fixes malleability'], ['P2TR (Taproot, 2021)', 'bc1p...', 'Schnorr signatures, more privacy']], color='blue', size=28))
beat(p, '''Ethereum uses a different design: the account model. Each account simply has a balance, like a bank account, and a nonce that counts its transactions, which stops replays. Compare them: U T X O is like cash, good for privacy and parallel checking. Accounts are like a bank balance, simpler for smart contracts.''',
     Tab(180, L(7), [380, 580, 580], 52, [['', 'UTXO model (Bitcoin)', 'Account model (Ethereum)'], ['Idea', 'cash notes', 'bank balance'], ['State', 'set of unspent outputs', 'balance + nonce per account'],
                                         ['Double spend check', 'is the input unspent?', 'nonce must be the next number'], ['Strengths', 'privacy, parallel checking', 'simple, good for smart contracts'],
                                         ['Used by', 'Bitcoin, Litecoin, Cardano', 'Ethereum, BNB Chain, Solana']], color='blue', size=28),
     Stamp(1550, L(14) - 6, 'MOST ASKED', rot=-6))

# ===================================================================================== CH 12: MINING & PROOF OF WORK
p = chapter(12, 'Chapter twelve. Mining and proof of work.')

p = page('How Mining Works', 12)
beat(p, '''Mining is how new blocks are made in Bitcoin. A miner collects transactions from the mempool, adds the coinbase transaction paying itself, computes the Merkle root, and builds the eighty-byte header. Then comes the puzzle: find a nonce so that the double SHA-256 hash of the header is below the target. Below the target means it starts with enough zeros.''',
     T(0, '[h:Mining] = making a new block by solving the proof-of-work puzzle', size=34, color='black'),
     *[T(1 + i, f'{i + 1}. {s}', x=200, size=31, color='black') for i, s in enumerate(['collect transactions from the mempool (highest fee first)', 'add the coinbase transaction (reward to me)',
                                                                                    'compute the Merkle root, build the 80-byte header',
                                                                                    'try nonce = 0, 1, 2, ... until  [h:SHA-256(SHA-256(header)) < target]'])])
beat(p, '''Because the hash is puzzle friendly, there's no shortcut: miners just try nonces, billions per second. When one miner finds a valid hash, it broadcasts the block. Other nodes check it with a single hash: hard to solve, easy to verify. The miner earns the block reward. A new block arrives about every ten minutes.''',
     T(6, 'No shortcut -> pure trial and error (billions of tries per second)', size=31, color='black'),
     T(7, '[h:Hard to solve, easy to verify]: anyone checks the block with ONE hash', size=31, color='black'),
     T(8, 'Reward = block subsidy (now 3.125 BTC) + fees;   one block every ≈ 10 minutes', size=31, color='black'))
beat(p, '''Mining hardware evolved fast. In 2009, people mined on normal C P Us. Then graphics cards, G P Us, then F P G As, and since 2013, A S I Cs: chips built only to compute SHA-256. Today, miners join mining pools: they share their work and split the rewards, so they get a small, steady income instead of a rare jackpot.''',
     Flow(180, L(10), ['CPU (2009)', 'GPU (2010)', 'FPGA (2011)', 'ASIC (2013+)'], w=300, h=74, gap=90, color='blue', size=28),
     T(13, '[h:Mining pools]: miners share work and split rewards -> steady income instead of a rare jackpot', size=30, color='black'))

p = page('Proof of Work: Numerical', 12)
NON = [find_nonce(POW_DATA, z) for z in (1, 2, 3, 4)]
beat(p, '''Let's do proof of work ourselves. Our block data is the text: block one, Alice to Bob five, previous hash zero zero zero zero. We append a nonce and compute SHA-256. Our target is: the hash must start with a certain number of zeros. Start at nonce zero, then one, two, three, and keep going.''',
     T(0, f'Data = "{POW_DATA}"   ->   hash( data | nonce )', size=31, color='black'),
     T(1, 'Goal: find a nonce whose SHA-256 starts with k zeros (hex)', size=31, color='black'))
beat(p, f'''For one leading zero, the first nonce that works is forty-three. For two zeros, eighty. For three zeros, seven hundred forty-one. And for four zeros, one thousand eight hundred. Each extra hex zero makes the puzzle sixteen times harder on average: expected tries are sixteen, two fifty-six, four thousand ninety-six, and sixty-five thousand five hundred thirty-six. We were a bit lucky with four zeros.''',
     Tab(180, L(2) + 10, [200, 220, 760, 360], 56, [['Zeros k', 'Nonce found', 'Hash', 'Expected tries 16ᵏ']] +
         [[k, n, h[:22] + '…', f'{16 ** k:,}'] for k, (n, h) in zip((1, 2, 3, 4), NON)], color='blue', size=28, fills={(4, 1): 'yellow'}))
beat(p, '''Real Bitcoin blocks today need about nineteen to twenty leading hex zeros: several times ten to the power twenty-three hash attempts per block on average, done by the whole network every ten minutes. And notice: if anyone changes the data, the hash changes, the nonce no longer works, and all that work must be redone. That's what makes the chain costly to rewrite.''',
     T(9, 'Each extra hex zero = [h:16 × more work].   Real Bitcoin blocks: about 19-20 leading zeros', size=31, color='black'),
     T(10, 'Change the data -> new hash -> the nonce fails -> redo all the work  =  [h:cost of rewriting history]', size=30, color='black'),
     T(12, 'Our Python blockchain in chapter 28 mines blocks exactly like this.', size=30, color='green'),
     Stamp(1550, L(1) - 10, 'NUMERICAL', rot=-6))

p = page('Difficulty Adjustment & Halving: Numerical', 12)
sup, eras, rows = btc_supply()
beat(p, f'''As more miners join, blocks would come faster. So Bitcoin adjusts the difficulty every two thousand sixteen blocks, which should take two weeks: fourteen days. New difficulty equals old difficulty times fourteen days, divided by the actual time taken. If the last two thousand sixteen blocks took twelve days, the factor is fourteen over twelve: one point one six seven, so it gets about seventeen percent harder. If they took twenty days, fourteen over twenty is zero point seven: thirty percent easier. The change is capped at four times either way, so two days gives exactly four.''',
     T(0, 'Every [h:2016 blocks] (should take 14 days):   [h:new = old × 14 days / actual days]   (max ×4 or ÷4)', size=30, color='black'),
     Tab(180, L(1) + 4, [300, 500, 520], 52, [['Actual time', 'Factor', 'Result'], ['12 days', f'14/12 = {difficulty_adjust(12)[1]:.3f}', '≈ 17% harder'],
                                             ['20 days', f'14/20 = {difficulty_adjust(20)[1]:.1f}', '30% easier'], ['2 days', f'14/2 = 7 -> capped at {difficulty_adjust(2)[1]:.0f}', '4 × harder (cap)']],
         color='blue', size=28))
beat(p, f'''The block subsidy halves every two hundred ten thousand blocks, about every four years. It started at fifty Bitcoin. After the April 2024 halving, it's three point one two five. Each era creates two hundred ten thousand times the subsidy: ten point five million in the first era, then five point two five million, and so on. Add up all thirty-three eras and the total supply is just under twenty-one million: twenty million, nine hundred ninety-nine thousand, nine hundred ninety-nine point nine seven six nine Bitcoin. The last satoshi will be mined around the year 2140.''',
     Tab(180, L(7) - 4, [160, 300, 380, 300], 46, [['Era', 'Subsidy (BTC)', 'New coins in era', 'Years']] +
         [[e, f'{r:g}', f'{c:,.0f}', y] for (e, r, c), y in zip(rows, ['2009-12', '2012-16', '2016-20', '2020-24', '2024-28 (now)', '2028-32'])],
         color='black', size=26, fills={(5, 1): 'yellow'}),
     T(0, 'Halving every', x=1400, y=L(8), size=30, color='black'), T(0, '[h:210,000 blocks]', x=1400, y=L(9), size=30, color='black'),
     T(0, '(≈ 4 years)', x=1400, y=L(10), size=30, color='black'),
     T(14, f'Total supply = Σ 210,000 × subsidy over {eras} eras = [h:{sup:,.4f} BTC] < 21 million  (last coin ≈ 2140)', size=29, color='black'),
     Stamp(1580, L(11) + 30, 'NUMERICAL', rot=-6))

# ===================================================================================== CH 13: FORKS, DOUBLE SPENDING & ATTACKS
p = chapter(13, 'Chapter thirteen. Forks, double spending, and attacks.')

p = page('Forks: Temporary, Soft and Hard', 13)
beat(p, '''Sometimes two miners find a block at almost the same time. Now the chain has two tips: a temporary fork. Each node follows the first one it saw. When the next block is found on one side, that branch becomes longer, everyone switches to it, and the other block becomes a stale, or orphan, block. Its transactions go back to the mempool. The rule is: follow the chain with the most total work, often called the longest chain.''',
     *[Box(180 + 190 * i, 330, 150, 80, f'#{100 + i}', 'blue', size=28, fill='sky') for i in range(3)],
     Arr(334, 370, 366, 370), Arr(524, 370, 556, 370),
     Box(800, 280, 150, 80, '#103a', 'green', size=28, fill='green'), Box(800, 420, 150, 80, '#103b', 'red', size=28, fill='pink'),
     Arr(714, 360, 796, 320), Arr(714, 380, 796, 460), Box(990, 280, 150, 80, '#104', 'green', size=28, fill='green'), Arr(954, 320, 986, 320),
     T(0, '<- longest (most work) chain wins', x=1170, y=330, size=29, color='green'), T(0, '<- stale / orphan block; its txs go back to the mempool', x=990, y=470, size=29, color='red'))
beat(p, '''Forks also happen when the rules change. A soft fork tightens the rules: new blocks are still valid for old nodes, so it's backward compatible. Examples: SegWit in 2017 and Taproot in 2021. A hard fork loosens or changes the rules so old nodes reject the new blocks: everyone must upgrade, or the chain splits in two. Examples: Bitcoin Cash in 2017, and Ethereum Classic in 2016, after the DAO hack.''',
     Tab(180, L(8) - 10, [320, 600, 620], 56, [['', 'Soft fork', 'Hard fork'], ['Rules', 'tightened', 'loosened or changed'], ['Old nodes', 'still accept new blocks', '[r:reject] new blocks'],
                                              ['Compatible?', 'backward compatible', 'not compatible; may split the chain'], ['Examples', 'SegWit (2017), Taproot (2021)', 'Bitcoin Cash (2017), Ethereum Classic (2016)']],
         color='blue', size=28),
     Stamp(1550, L(14) - 10, 'COMPARE', rot=-6))

p = page('Double Spend & the 51% Attack: Numerical', 13)
QS = [.10, .15, .20, .25, .30, .35, .40, .45]
beat(p, '''Here's a double-spend attack. The attacker pays a merchant and waits for the merchant to deliver. Meanwhile, the attacker secretly mines a private chain where that payment never happened. If the private chain ever becomes longer than the honest chain, the attacker publishes it, everyone switches, and the payment vanishes. With more than fifty percent of the hash power, the attacker will eventually win. That's the fifty-one percent attack.''',
     T(0, 'Pay the merchant -> secretly mine a chain [r:without] that payment -> publish it once it is longer', size=31, color='black'),
     T(1, '[h:51% attack]: with more than half the hash power, the attacker eventually always wins', size=31, color='red'))
beat(p, '''But if the attacker has less than half, the chance of catching up falls quickly with every confirmation. Satoshi's whitepaper gives this formula, where q is the attacker's share of the hash power, p is one minus q, and z is the number of confirmations the merchant waits for. Lambda is z times q over p.''',
     Box(180, L(3) - 6, 1540, 104, None, 'blue', fill='sky'),
     T(3, '[k:P(attacker catches up) = 1 - Σₖ₌₀ᶻ  ( λᵏ e⁻λ / k! ) · ( 1 - (q/p)ᶻ⁻ᵏ ),     λ = z · q / p]', x=210, y=L(3) + 26, size=31, color='black'),
     T(4, 'q = attacker\'s share of hash power,  p = 1 - q,  z = confirmations the merchant waits for', x=210, y=L(4) + 22, size=27, color='black'))
beat(p, f'''With ten percent of the hash power: after one confirmation, the attacker succeeds about twenty percent of the time. After two, about five percent. After five, about zero point one percent, and after six, zero point nought two four percent. With thirty percent: after five confirmations, still about seventeen point seven percent, and after ten, about four percent. And the right table, from the whitepaper: the confirmations needed to push the risk below zero point one percent. Five confirmations at ten percent, twenty-four at thirty percent, and three hundred forty at forty-five percent.''',
     Tab(180, L(6), [120, 170, 240], 48, [['q', 'z', 'P']] + [[q, z, f'{nakamoto(q, z):.7f}'] for q, z in [(.1, 1), (.1, 2), (.1, 5), (.1, 6), (.3, 5), (.3, 10), (.45, 10)]],
         color='blue', size=26, fills={(4, 2): 'yellow'}),
     Tab(900, L(6), [220, 380], 48, [['q', 'z needed (P < 0.1%)']] + [[f'{q:.2f}', z_needed(q)] for q in QS], color='black', size=26, fills={(1, 1): 'yellow', (5, 1): 'yellow'}),
     T(0, 'from Nakamoto\'s', x=1560, y=L(8), size=28, color='green'), T(0, 'whitepaper ✓', x=1560, y=L(9), size=28, color='green'),
     Stamp(1560, L(12), 'NUMERICAL', rot=-6))

p = page('Attacks on Blockchains', 13)
ATT = [('51% attack', 'majority hash power rewrites recent history', 'many confirmations; large networks'), ('Double spend', 'spend the same coins twice (race / Finney attack)', 'wait for confirmations'),
       ('Sybil attack', 'one attacker creates many fake identities/nodes', 'PoW / PoS make votes cost money'), ('Eclipse attack', 'surround a node so it only hears the attacker', 'many random peers, diverse connections'),
       ('Selfish mining', 'hide found blocks to waste others\' work', 'better block propagation rules'), ('DDoS / spam', 'flood the network with junk', 'fees, size limits, gas'),
       ('Long-range (PoS)', 'rewrite history using old validator keys', 'checkpoints, weak subjectivity'), ('Nothing-at-stake (PoS)', 'vote on every fork for free', 'slashing (lose your stake)')]
beat(p, '''These are the attacks to know for the exam, with their defences. The fifty-one percent attack and double spending we just saw: the defence is waiting for confirmations. A Sybil attack creates thousands of fake identities: proof of work and proof of stake make every vote cost real money, so fake identities don't help. An eclipse attack surrounds a victim node so it only hears the attacker: connect to many random peers.''',
     Tab(180, 236, [330, 640, 570], 56, [['Attack', 'What happens', 'Defence']] + [list(r) for r in ATT[:4]], color='blue', size=27))
beat(p, '''Selfish mining: a miner hides blocks it found to waste other miners' work. Denial of service: flooding the network, stopped by fees and limits. And two attacks specific to proof of stake: the long-range attack, rewriting history with old validator keys, stopped with checkpoints; and nothing-at-stake, voting on every fork because it's free, stopped by slashing: you lose part of your stake if you cheat.''',
     Tab(180, 236 + 5 * 56, [330, 640, 570], 56, [list(r) for r in ATT[4:]], color='blue', size=27, hdr=False),
     Stamp(1550, L(13), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 14: WALLETS
p = chapter(14)

p = page('Types of Wallets', 14)
beat(p, '''A wallet doesn't actually store coins: the coins live on the blockchain. A wallet stores your keys, and signs transactions for you. Wallets are hot, meaning connected to the internet, like mobile apps and browser extensions such as MetaMask. Or cold, kept offline, like hardware wallets and paper wallets. Hot is convenient; cold is safer for large amounts.''',
     T(0, 'A wallet stores your [h:keys], not your coins (coins live on the blockchain)', size=34, color='black'),
     Tab(180, L(1) + 10, [340, 340, 520, 340], 56, [['Wallet', 'Hot / cold', 'Example', 'Best for'], ['Mobile / desktop app', 'hot', 'Trust Wallet, Electrum', 'daily use'],
                                                  ['Browser extension', 'hot', 'MetaMask (we use it in ch 33)', 'DApps'], ['Hardware', 'cold', 'Ledger, Trezor', 'large amounts'],
                                                  ['Paper', 'cold', 'keys printed on paper', 'long-term storage']], color='blue', size=28))
beat(p, '''Wallets are also custodial or non-custodial. With a custodial wallet, like an exchange account, someone else holds your keys. You trust them, as with a bank. With a non-custodial wallet, only you hold the keys. Remember the famous saying: not your keys, not your coins. And a multisig wallet needs several keys to sign, for example two of three: great for companies and for safety.''',
     T(8, '[h:Custodial] (exchange holds the keys) vs [h:non-custodial] (only you hold the keys)', size=31, color='black'),
     T(9, '"[r:Not your keys, not your coins]"', x=260, size=34, color='black'),
     T(11, '[h:Multisig] wallet: needs m of n keys to sign, e.g. 2-of-3  (companies, extra safety)', size=31, color='black'),
     Stamp(1550, L(13), 'COMPARE', rot=-6))

p = page('Seed Phrases & HD Wallets: Numerical', 14)
b12, e12, c12 = seed_bits(12); b24, e24, c24 = seed_bits(24)
beat(p, f'''Modern wallets use a seed phrase, defined in B I P thirty-nine: twelve or twenty-four words from a list of two thousand forty-eight words. Each word carries eleven bits, because two to the eleven is two thousand forty-eight. So twelve words carry one hundred thirty-two bits: one hundred twenty-eight bits of randomness, plus a four-bit checksum. Twenty-four words carry two hundred sixty-four bits: two hundred fifty-six random, plus eight checksum bits.''',
     T(0, '[h:Seed phrase] (BIP-39): 12 or 24 words from a list of [h:2048] words;  2¹¹ = 2048 -> 11 bits per word', size=31, color='black'),
     Tab(180, L(1) + 10, [260, 380, 380, 380], 54, [['Words', 'Total bits', 'Random (entropy)', 'Checksum'], [12, f'12 × 11 = {b12}', e12, c12], [24, f'24 × 11 = {b24}', e24, c24]],
         color='blue', size=29))
beat(p, '''How safe is that? With one hundred twenty-eight random bits, there are two to the one hundred twenty-eight possible seeds, about three point four times ten to the thirty-eight. Guessing someone's seed is hopeless. But anyone who sees your seed words owns everything. So: write it on paper, never type it into a website, never share a photo of it, and never give it to anyone who says they're from support.''',
     T(5, '2¹²⁸ ≈ [h:3.4 × 10³⁸] possible seeds -> guessing is hopeless', size=32, color='black'),
     T(6, '[r:But anyone who sees your words owns everything]: write on paper, never type into a website, never share', size=29, color='black'))
beat(p, '''One seed creates all your keys. A hierarchical deterministic wallet, H D wallet, from B I P thirty-two, derives a whole tree of keys from that one seed. A standard path, from B I P forty-four, tells the wallet which key to use. For Ethereum it's m slash forty-four slash sixty slash zero slash zero slash zero: account zero, address zero. Bitcoin uses coin type zero. So one backup, the seed, restores every account.''',
     Flow(180, L(8), ['seed phrase', 'master key (m)', 'm/44\'/60\'/0\'/0/0', 'address 0x...'], w=330, h=80, gap=70, color='blue', size=27),
     T(11, '[h:HD wallet] (BIP-32): one seed -> a tree of keys.   Path (BIP-44): m / purpose\' / coin\' / account\' / change / index', size=29, color='black'),
     T(12, 'coin type: 0 = Bitcoin, 60 = Ethereum  ->  [h:one backup restores every account]', size=30, color='black'),
     Stamp(1550, L(14) - 6, 'NUMERICAL', rot=-6))

# ===================================================================================== CH 15: CONSENSUS & BFT
p = chapter(15, 'Chapter fifteen. Consensus and Byzantine fault tolerance.')

p = page('What Is Consensus?', 15)
beat(p, '''Consensus is how many nodes agree on one value, here, the next block, even when some nodes fail. A good consensus algorithm has three properties. Agreement, or safety: all honest nodes decide the same thing. Validity: the decided value was actually proposed by someone. And termination, or liveness: the nodes eventually decide.''',
     T(0, '[h:Consensus]: many nodes agree on one value (the next block), even if some fail', size=34, color='black'),
     *Bul(1, '[h:Agreement (safety)]: all honest nodes decide the same thing', size=31),
     *Bul(2, '[h:Validity]: the decided value was proposed by someone', size=31),
     *Bul(3, '[h:Termination (liveness)]: nodes eventually decide', size=31))
beat(p, '''Nodes can fail in two ways. A crash fault: the node simply stops. A Byzantine fault: the node behaves arbitrarily, it can lie, send different messages to different nodes, or attack. Algorithms that survive crashes are crash fault tolerant, C F T, like Raft and Paxos. Algorithms that survive liars are Byzantine fault tolerant, B F T, like P B F T. Public blockchains need B F T, because anyone can join, including attackers.''',
     Tab(180, L(5) + 10, [360, 580, 600], 56, [['', 'Crash fault tolerant (CFT)', 'Byzantine fault tolerant (BFT)'], ['Fault', 'node stops (crash)', 'node lies or attacks'],
                                             ['Nodes needed', 'n ≥ 2f + 1', 'n ≥ 3f + 1'], ['Examples', 'Raft, Paxos', 'PBFT, Tendermint, PoW/PoS (probabilistic)'],
                                             ['Used in', 'private / permissioned systems', 'public blockchains, consortiums']], color='blue', size=28),
     T(13, 'FLP result (1985): no deterministic algorithm guarantees consensus in a fully asynchronous network with even one crash', size=26, color='green'))

p = page('The Byzantine Generals Problem: Numerical', 15)
GP = [(500, 330), (300, 560), (700, 560)]
beat(p, '''The Byzantine generals problem, by Lamport, Shostak and Pease in 1982. Several generals surround a city. They must all attack together or all retreat, but they talk only by messenger, and some generals are traitors who send different messages to different people. With three generals and one traitor, it's impossible: if the commander says attack to one and retreat to the other, the honest lieutenant can't tell who is lying.''',
     T(0, '[h:Byzantine Generals Problem]: Lamport, Shostak & Pease (1982)', size=34, color='black'),
     Ell(430, 420, 140, 110, 'city', 'grey', size=28),
     Node(GP[0], 'C', 'red', r=44, size=30), Node(GP[1], 'L1', 'blue', r=44, size=30), Node(GP[2], 'L2', 'blue', r=44, size=30),
     Arr(470, 372, 330, 516, 'red', '"attack"', lx=-70, ly=-10), Arr(530, 372, 670, 516, 'red', '"retreat"', lx=70, ly=-10),
     Arr(348, 580, 652, 580, 'grey', 'what did C tell you?', ly=40, both=True),
     T(0, 'n = 3, f = 1: [r:impossible]', x=860, y=L(3), size=32, color='black'), T(0, 'C (traitor) says different things;', x=860, y=L(4), size=30, color='black'),
     T(0, 'L1 cannot tell who is lying', x=860, y=L(5), size=30, color='black'))
beat(p, f'''The result: to tolerate f traitors, you need at least three f plus one nodes in total, and decisions need a quorum of two f plus one votes. Why two f plus one? Any two quorums then overlap in at least f plus one nodes, so at least one honest node is in both, and they can't decide differently. With four nodes, you can tolerate one traitor, quorum three. Seven nodes: two traitors, quorum five. Ten nodes: three traitors, quorum seven. Crash-only systems need just two f plus one nodes.''',
     Box(180, L(8) - 4, 1540, 60, None, 'red', fill='pink'),
     T(8, '[k:BFT: n ≥ 3f + 1 nodes,  quorum = 2f + 1]     (CFT: n ≥ 2f + 1, quorum = f + 1 majority)', x=210, y=L(8) + 34, size=31, color='black'),
     Tab(180, L(10) - 4, [260, 380, 380], 52, [['Nodes n', 'Traitors f = ⌊(n-1)/3⌋', 'Quorum 2f + 1']] + [[n, *bft(n)] for n in (4, 7, 10)], color='blue', size=28),
     T(0, 'Two quorums of 2f+1 overlap in', x=1260, y=L(11), size=28, color='black'), T(0, '≥ f+1 nodes -> at least one honest', x=1260, y=L(12), size=28, color='black'),
     Stamp(1580, L(1) + 20, 'NUMERICAL', rot=-6))

p = page('Nakamoto Consensus & Finality', 15)
beat(p, '''Bitcoin solved the Byzantine generals problem in an open network, where anyone can join, with Nakamoto consensus: proof of work decides who proposes the next block, and the longest, most-work chain decides which history is true. Fake identities don't help, because votes are measured in computing power, not in node count.''',
     T(0, '[h:Nakamoto consensus] = proof of work (who proposes) + longest/most-work chain rule (which history)', size=31, color='black'),
     T(1, 'Votes = computing power, not node count -> [h:Sybil-resistant] in an open network', size=31, color='black'))
beat(p, '''An important difference is finality. Bitcoin's finality is probabilistic: a block is never one hundred percent final, but each confirmation makes reversal exponentially less likely. Classic B F T algorithms like P B F T give deterministic finality: once committed, a block is final, instantly. Ethereum's proof of stake gives economic finality after about two epochs, roughly thirteen minutes.''',
     Tab(180, L(3), [380, 580, 580], 58, [['', 'Probabilistic finality', 'Deterministic finality'], ['Meaning', 'reversal less likely with each block', 'final once committed'],
                                         ['Examples', 'Bitcoin (wait ~6 blocks)', 'PBFT, Tendermint, Fabric with BFT'], ['Network size', 'thousands of open nodes', 'tens of known nodes']], color='blue', size=28),
     T(9, 'Ethereum PoS: [h:economic finality] after 2 epochs ≈ 12.8 minutes (reverting it would burn huge stakes)', size=30, color='black'),
     Stamp(1550, L(12), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 16: PROOF OF STAKE & OTHERS
p = chapter(16, 'Chapter sixteen. Proof of stake, and other consensus mechanisms.')

p = page('Proof of Stake: Numerical', 16)
ch = POS['mine'] / POS['total']; slots_day = 86400 // ETH_SLOT
beat(p, '''In proof of stake, there's no mining. Validators lock up coins as a stake, and the protocol picks who proposes the next block, with chance proportional to their stake. Cheating, like signing two different blocks, is punished by slashing: part of the stake is destroyed. In Ethereum, a validator stakes at least thirty-two E T H.''',
     T(0, '[h:Proof of stake]: validators lock coins (stake); chance to propose ∝ stake', size=34, color='black'),
     T(1, 'Cheat (e.g. sign two blocks) -> [r:slashing]: part of the stake is destroyed', size=31, color='black'),
     T(2, 'Ethereum: minimum [h:32 ETH] per validator (since Pectra 2025, up to 2048 ETH per validator)', size=31, color='black'))
beat(p, f'''A numerical. You stake thirty-two E T H, and the total staked in our small network is one thousand E T H. Your chance of being picked for any slot is thirty-two over one thousand: three point two percent. Ethereum has a slot every twelve seconds, so there are seven thousand two hundred slots a day. Expected blocks you propose per day: seven thousand two hundred times zero point zero three two, which is two hundred thirty point four.''',
     T(4, f'You stake {POS["mine"]} ETH; total staked = {POS["total"]} ETH  ->  P(chosen) = 32/1000 = [h:{ch:.1%}]', size=31, color='black'),
     T(5, f'Slot = {ETH_SLOT} s  ->  86400 / 12 = {slots_day:,} slots per day  ->  expected blocks = {slots_day:,} × {ch} = [h:{slots_day * ch:.1f}] per day', size=30, color='black'))
beat(p, f'''Ethereum's timing: a slot is twelve seconds, and an epoch is thirty-two slots: three hundred eighty-four seconds, which is six point four minutes. A block becomes final after two epochs: twelve point eight minutes. Ethereum switched from proof of work to proof of stake in The Merge, on the fifteenth of September 2022, which cut its energy use by about ninety-nine point nine five percent.''',
     T(7, f'Epoch = {ETH_EPOCH} slots × {ETH_SLOT} s = {ETH_EPOCH * ETH_SLOT} s = [h:{ETH_EPOCH * ETH_SLOT / 60:.1f} min];   finality ≈ 2 epochs = [h:{2 * ETH_EPOCH * ETH_SLOT / 60:.1f} min]', size=31, color='black'),
     T(8, '[h:The Merge] (15 Sept 2022): Ethereum PoW -> PoS;  energy use fell by ≈ 99.95%', size=31, color='black'),
     Tab(180, L(9) - 10, [400, 570, 570], 52, [['', 'Proof of Work', 'Proof of Stake'], ['Who makes blocks', 'miners (hash power)', 'validators (stake)'],
                                              ['Energy', 'very high', '≈ 99.95% less'], ['Punishment', 'wasted electricity', 'slashing of stake'], ['Examples', 'Bitcoin, Litecoin', 'Ethereum, Cardano, Solana']],
         color='blue', size=27),
     Stamp(1550, L(3) + 10, 'NUMERICAL', rot=-6))

p = page('Other Consensus Mechanisms', 16)
OC = [('DPoS (delegated PoS)', 'holders vote for a few block producers', 'EOS, Tron'), ('PoA (proof of authority)', 'known, approved validators sign blocks', 'VeChain, private networks'),
      ('PoET (elapsed time)', 'random wait time in trusted hardware (Intel SGX)', 'Hyperledger Sawtooth'), ('PoB (proof of burn)', 'burn coins to earn the right to mine', 'Slimcoin, Counterparty'),
      ('PoSpace / PoC', 'prove you reserved disk space', 'Chia, Filecoin'), ('PoH (proof of history)', 'a hash-based clock orders events (used with PoS)', 'Solana'),
      ('PoI (importance)', 'stake + how active you are', 'NEM'), ('PBFT / Raft', 'voting among known nodes (next chapter)', 'Hyperledger Fabric')]
beat(p, '''Beyond proof of work and proof of stake, there are many others. Delegated proof of stake: holders vote for a small number of block producers, fast but more centralised, like EOS and Tron. Proof of authority: a few known, trusted validators sign blocks, used in private networks. Proof of elapsed time: each node waits a random time measured inside trusted hardware, used in Hyperledger Sawtooth. Proof of burn: you destroy coins to earn mining rights.''',
     Tab(180, 236, [440, 720, 380], 56, [['Mechanism', 'Idea', 'Example']] + [list(r) for r in OC[:4]], color='blue', size=27))
beat(p, '''Proof of space, or capacity: prove you've reserved disk space instead of burning electricity, like Chia and Filecoin. Proof of history: a hash-based clock that orders events, used with proof of stake in Solana. Proof of importance considers how active you are. And voting algorithms like P B F T and Raft, for permissioned chains, which we'll see next.''',
     Tab(180, 236 + 5 * 56, [440, 720, 380], 56, [list(r) for r in OC[4:]], color='blue', size=27, hdr=False),
     Stamp(1550, L(13), 'LIST THESE', rot=-6))

# ===================================================================================== CH 17: PBFT & RAFT
p = chapter(17, 'Chapter seventeen. P B F T and Raft.')

p = page('PBFT: Three Phases', 17)
RX, RY = 380, [330, 410, 490, 570]; PX = [380, 560, 820, 1080, 1260]
pp, pr, cm = pbft_messages(4)
beat(p, '''P B F T, practical Byzantine fault tolerance, was published by Castro and Liskov in 1999. There are n equals three f plus one replicas. One is the primary, or leader; the others are backups. It works in three phases. First, the client sends a request to the primary. In the pre-prepare phase, the primary gives the request a sequence number and sends it to all the backups.''',
     T(0, '[h:PBFT] (Castro & Liskov, 1999): n = 3f + 1 replicas, one [h:primary] (leader) + backups', size=33, color='black'),
     *[x for i, y in enumerate(RY) for x in (T(0, ['R0 primary', 'R1', 'R2', 'R3'][i], x=180, y=y + 10, size=26, color='red' if i == 0 else 'blue'), Ln([(RX, y), (1400, y)], 'grey', 2))],
     *[T(0, s, x=x, y=300, size=24, color='black') for s, x in zip(['request', 'pre-prepare', 'prepare', 'commit', 'reply'], [246, 405, 648, 912, 1140])],
     Arr(332, 304, 378, 326, 'black'), *[Arr(PX[0], RY[0], PX[1], RY[j], 'red', head=True) for j in (1, 2, 3)])
beat(p, f'''In the prepare phase, every backup that accepts it broadcasts a prepare message to all other replicas. When a replica has two f matching prepares, it moves on. In the commit phase, every replica broadcasts a commit message. When a replica has two f plus one matching commits, it executes the request and replies to the client. The client waits for f plus one matching replies. With four replicas: three pre-prepare messages, nine prepare, and twelve commit. That's order n squared messages, which is why P B F T works only for tens of nodes, not thousands.''',
     *[Arr(PX[1] + 10, RY[i], PX[2], RY[j], 'blue') for i in (1, 2, 3) for j in range(4) if j != i],
     *[Arr(PX[2] + 10, RY[i], PX[3], RY[j], 'green') for i in range(4) for j in range(4) if j != i],
     *[Arr(PX[3] + 10, RY[i], PX[4], 640, 'grey') for i in range(4)], T(0, 'client gets', x=1290, y=680, size=24, color='black'), T(0, 'f+1 equal replies', x=1290, y=706, size=24, color='black'),
     Tab(180, L(10) - 10, [420, 420, 420, 280], 52, [['Pre-prepare (n-1)', 'Prepare (n-1)²', 'Commit n(n-1)', 'Total'], [pp, pr, cm, pp + pr + cm]], color='blue', size=28),
     T(13, 'Messages grow as [h:O(n²)] -> PBFT suits tens of known nodes (permissioned chains), not thousands', size=30, color='black'),
     Stamp(1560, L(1), 'DIAGRAM', rot=-6))
beat(p, '''And if the primary is faulty or slow? The backups time out and run a view change, electing the next replica as the new primary. P B F T gives deterministic finality, tolerates f Byzantine replicas out of three f plus one, and inspired modern B F T protocols like Tendermint and HotStuff, and the SmartBFT ordering service in Hyperledger Fabric version three.''',
     T(14, 'Faulty primary -> [h:view change] elects a new one.   Inspired Tendermint, HotStuff, Fabric v3 SmartBFT', size=28, color='green'))

p = page('Raft Consensus', 17)
beat(p, '''Raft, by Ongaro and Ousterhout in 2014, is a crash-fault-tolerant algorithm designed to be easy to understand. Each node is a follower, a candidate, or the leader. Time is divided into terms. Followers expect regular heartbeats from the leader. If a follower hears nothing before its random timeout, it becomes a candidate, increases the term, and asks for votes. A candidate with votes from a majority becomes the leader.''',
     T(0, '[h:Raft] (Ongaro & Ousterhout, 2014): crash fault tolerant, built to be understandable', size=33, color='black'),
     Box(200, 340, 260, 90, 'Follower', 'blue', size=32, fill='sky'), Box(780, 340, 260, 90, 'Candidate', 'green', size=32, fill='green'), Box(1360, 340, 260, 90, 'Leader', 'red', size=32, fill='pink'),
     Arr(464, 370, 776, 370, 'black', 'timeout: start election', ly=-14), Arr(1044, 370, 1356, 370, 'black', 'majority of votes', ly=-14),
     Arr(1360, 430, 460, 430, 'grey', 'sees a higher term', curve=-90, ly=66))
beat(p, '''The leader then handles log replication. Clients send commands to the leader. The leader appends each entry to its log and sends it to the followers. Once a majority have stored it, the entry is committed, applied, and the client gets the answer. If the leader crashes, a new election starts. Because decisions need a majority, n nodes tolerate n minus one over two crashes: three nodes tolerate one, five tolerate two, seven tolerate three.''',
     T(9, '[h:Log replication]: leader appends entry -> sends to followers -> majority stored -> [h:committed]', size=31, color='black'),
     Tab(180, L(10) + 4, [300, 380, 420], 52, [['Nodes n', 'Majority n/2 + 1', 'Crashes tolerated']] + [[n, *raft(n)] for n in (3, 5, 7)], color='blue', size=28),
     T(0, 'Raft is used in etcd, Consul,', x=1300, y=L(11), size=29, color='black'), T(0, 'and Hyperledger Fabric\'s', x=1300, y=L(12), size=29, color='black'),
     T(0, 'ordering service (v2+)', x=1300, y=L(13), size=29, color='black'),
     Stamp(1580, L(9) - 30, 'NUMERICAL', rot=-6))

p = page('Consensus Comparison', 17)
beat(p, '''Let's put all four together, a very common exam question. Proof of work: Byzantine tolerant up to under fifty percent of hash power, probabilistic finality, huge energy, thousands of open nodes. Proof of stake: under one third of stake for finality, economic finality in minutes, low energy. P B F T: under one third of nodes, instant finality, but only tens of nodes. Raft: crash faults only, less than half the nodes, used in trusted, permissioned settings.''',
     Tab(180, 236, [300, 310, 310, 310, 310], 60, [['', 'PoW', 'PoS', 'PBFT', 'Raft'], ['Fault type', 'Byzantine', 'Byzantine', 'Byzantine', 'crash only'],
                                                  ['Tolerates', '< 50% hash power', '< 1/3 stake (finality)', 'f of 3f+1 nodes', 'f of 2f+1 nodes'],
                                                  ['Finality', 'probabilistic', 'economic (~13 min)', 'deterministic, instant', 'deterministic'],
                                                  ['Energy', 'very high', 'low', 'low', 'low'], ['Network', 'open, thousands', 'open, thousands', 'permissioned, tens', 'permissioned'],
                                                  ['Example', 'Bitcoin', 'Ethereum', 'Fabric v3 (SmartBFT)', 'Fabric v2, etcd']], color='blue', size=27),
     Stamp(1550, L(14) - 10, 'MOST ASKED', rot=-6))
