# ===================================================================================== CH 18: ETHEREUM ARCHITECTURE
p = chapter(18, 'Unit four: Ethereum and smart contracts. Chapter eighteen. Ethereum architecture.')

p = page('Ethereum: The World Computer', 18)
beat(p, '''Bitcoin is programmable money with a deliberately limited script. Ethereum, proposed by Vitalik Buterin in 2013 and launched on the thirtieth of July 2015, is a programmable blockchain: a world computer. Anyone can deploy programs, called smart contracts, and everyone runs them the same way. Its currency is ether, E T H. The smallest unit is the wei: one E T H is ten to the eighteen wei, and one gway is ten to the nine wei, the unit used for gas prices.''',
     T(0, '[h:Ethereum]: a programmable blockchain, a "world computer" (Vitalik Buterin; whitepaper 2013, launch 30 July 2015)', size=30, color='black'),
     Tab(180, L(1) + 6, [300, 500], 52, [['Unit', 'Value'], ['1 ETH', '10¹⁸ wei'], ['1 gwei', '10⁹ wei = 10⁻⁹ ETH'], ['1 wei', 'smallest unit']], color='blue', size=28),
     T(0, 'gas prices are quoted in [h:gwei]', x=1060, y=L(3), size=30, color='black'), T(0, 'amounts in contracts use [h:wei]', x=1060, y=L(4), size=30, color='black'))
beat(p, '''Ethereum has two types of accounts. An externally owned account, E O A, is controlled by a private key: that's your MetaMask account. A contract account is controlled by its code: it has no private key, and it only acts when called. Every account has four fields: the nonce, the balance in wei, the storage root, and the code hash.''',
     Tab(180, L(6) + 4, [400, 570, 570], 54, [['', 'Externally owned account (EOA)', 'Contract account'], ['Controlled by', 'a private key (you)', 'its code'], ['Has code?', 'no', 'yes (EVM bytecode)'],
                                             ['Can start a transaction?', 'yes', 'no, only reacts when called'], ['Example', 'your MetaMask account', 'a token or voting contract']], color='blue', size=28),
     T(13, 'Every account: [h:nonce · balance (wei) · storageRoot · codeHash]', size=31, color='black'),
     Stamp(1550, L(13) - 10, 'COMPARE', rot=-6))

p = page('The EVM, Transactions & Calldata: Numerical', 18)
beat(p, '''Smart contracts run in the Ethereum Virtual Machine, the E V M. It's a stack machine with two hundred fifty-six bit words, running bytecode: simple opcodes like PUSH, ADD, S LOAD and S STORE. Every node runs the same code on the same input and must get exactly the same result, so the E V M is deterministic and sandboxed: no internet, no random numbers, no clock except the block. You write Solidity, the compiler produces bytecode for the chain, and an A B I that describes the functions for apps.''',
     T(0, '[h:EVM]: stack machine, 256-bit words, runs [h:bytecode] (PUSH1, ADD, SLOAD, SSTORE, CALL, ...)', size=31, color='black'),
     T(1, 'Deterministic + sandboxed: no internet, no true randomness; same input -> same result on every node', size=30, color='black'),
     Flow(180, L(2) + 10, ['Solidity code\n(.sol)', 'solc compiler', 'bytecode -> chain\nABI -> your app'], w=400, h=90, gap=110, color='blue', size=28))
TO = eth_address(1)[2]
beat(p, f'''A transaction has these fields: the nonce, the to address, the value in wei, the data, the gas limit, the two fee fields, the chain I D, and the signature. To call a function, the data field starts with the function selector: the first four bytes of the Keccak hash of the function's signature. For transfer, address comma uint two fifty-six, that's a nine oh five nine c b b. Then each argument is padded to thirty-two bytes. So sending one hundred tokens to our famous address gives exactly this calldata.''',
     T(5, 'Transaction: nonce · to · value (wei) · [h:data] · gasLimit · maxFeePerGas · maxPriorityFeePerGas · chainId · signature', size=28, color='black'),
     T(6, f'selector = first 4 bytes of Keccak-256("transfer(address,uint256)") = [h:{selector("transfer(address,uint256)")}]', size=30, color='black'),
     Card(L(7) - 6, [selector('transfer(address,uint256)')[2:] + '   <- function selector (4 bytes)', '000000000000000000000000' + TO[2:].lower() + '   <- to (32 bytes)',
                     f'{100:064x}'[:40] + '…' + f'{100:064x}'[-8:] + '   <- amount = 100 = 0x64 (32 bytes)'], f'calldata for transfer({TO[:6]}…, 100)', size=25, gap=40),
     T(12, f'Events: topic 0 = Keccak-256("Transfer(address,address,uint256)") = 0xddf252ad1be2c89b…  (wallets and apps listen for it)', size=27, color='green'),
     Stamp(1580, L(1) + 10, 'NUMERICAL', rot=-6))

p = page('Ethereum Today: Layers, Clients & Upgrades', 18)
UPG = [('London', 'Aug 2021', 'EIP-1559: base fee is burned'), ('The Merge', '15 Sep 2022', 'proof of work -> proof of stake'), ('Shanghai / Capella', 'Apr 2023', 'staked ETH can be withdrawn'),
       ('Dencun', 'Mar 2024', 'EIP-4844 "blobs": cheap data for rollups'), ('Pectra', 'May 2025', 'smart EOAs (EIP-7702), validators up to 2048 ETH'), ('Fusaka', '3 Dec 2025', 'PeerDAS: more blobs, nodes sample data'),
       ('Glamsterdam', 'planned 2027', 'on testnets now; faster, cheaper blocks')]
beat(p, '''Since The Merge, every Ethereum node runs two programs. The execution layer runs transactions and the E V M: clients like Geth, Nethermind, Besu, Erigon and Reth. The consensus layer runs proof of stake: clients like Prysm, Lighthouse, Teku, Nimbus and Lodestar. Having many independent clients means one bug can't take down the whole network.''',
     Box(180, 250, 720, 120, 'Consensus layer (proof of stake)\nPrysm · Lighthouse · Teku · Nimbus · Lodestar', 'red', size=26, fill='pink'),
     Box(180, 400, 720, 120, 'Execution layer (transactions, EVM)\nGeth · Nethermind · Besu · Erigon · Reth', 'blue', size=26, fill='sky'),
     Arr(540, 372, 540, 398, 'black', both=True),
     T(0, 'one node = 2 programs (since The Merge)', x=960, y=300, size=30, color='black'), T(0, '[h:client diversity]: one bug cannot', x=960, y=354, size=30, color='black'),
     T(0, 'take down the whole network', x=960, y=408, size=30, color='black'))
beat(p, '''Ethereum keeps improving through hard-fork upgrades. London, in 2021, brought E I P 1559 fee burning. The Merge in 2022. Shanghai in 2023 allowed staking withdrawals. Dencun in 2024 added blobs, cheap data for rollups. Pectra in May 2025 gave normal accounts smart-wallet powers. Fusaka, on the third of December 2025, added PeerDAS, so nodes only sample blob data. And Glamsterdam is next, on test networks now and planned for 2027. For practice, apps use the Sepolia test network, chain I D one one one five five one one one.''',
     Tab(180, L(6) + 10, [330, 230, 980], 46, [['Upgrade', 'When', 'What it brought']] + [list(r) for r in UPG], color='blue', size=26, fills={(6, 0): 'yellow'}),
     T(14, 'Test networks: [h:Sepolia] for apps (chain ID 11155111), Hoodi for validators.  Goerli and Rinkeby are shut down.', size=28, color='green'))

p = page('Bitcoin vs Ethereum', 18)
beat(p, '''And the comparison you're most likely to get: Bitcoin versus Ethereum. Bitcoin, from 2009, is digital money; Ethereum, from 2015, is a programmable platform. Bitcoin uses the U T X O model; Ethereum uses accounts. Bitcoin Script is limited, with no loops; Ethereum's E V M is Turing complete, with gas to stop infinite loops. Bitcoin uses proof of work with ten-minute blocks; Ethereum uses proof of stake with twelve-second slots. Bitcoin's supply is capped at twenty-one million; ether has no fixed cap, but E I P 1559 burns part of every fee. Bitcoin uses SHA-256; Ethereum uses Keccak-256.''',
     Tab(180, 236, [360, 590, 590], 56, [['', 'Bitcoin', 'Ethereum'], ['Launched', '2009 (Satoshi Nakamoto)', '2015 (Vitalik Buterin)'], ['Purpose', 'digital money', 'programmable platform (smart contracts)'],
                                         ['Model', 'UTXO', 'accounts (balance + nonce)'], ['Programming', 'Script: limited, no loops', 'EVM: Turing-complete, gas-limited'],
                                         ['Consensus', 'proof of work', 'proof of stake (since 2022)'], ['Block time', '≈ 10 minutes', '12-second slots'],
                                         ['Supply', 'capped at 21 million', 'no fixed cap; fees partly burned'], ['Hash', 'SHA-256 (double)', 'Keccak-256'],
                                         ['Smallest unit', 'satoshi = 10⁻⁸ BTC', 'wei = 10⁻¹⁸ ETH']], color='blue', size=28),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

# ===================================================================================== CH 19: GAS & FEES
p = chapter(19, 'Chapter nineteen. Gas and fees.')

p = page('What Is Gas?', 19)
OPS = [('ADD', '3'), ('MUL', '5'), ('KECCAK256', '30 + 6 per word'), ('SLOAD (cold)', '2,100'), ('SSTORE (0 -> non-zero)', '20,000 (+2,100 cold)'), ('plain ETH transfer', '21,000'),
       ('create a contract', '32,000 + code')]
beat(p, '''Gas measures how much computation a transaction needs. Every E V M opcode has a fixed gas cost. Adding two numbers costs three gas. Reading storage costs two thousand one hundred. Writing a new value to storage is very expensive: twenty thousand gas, because every node must store it forever. A plain E T H transfer costs exactly twenty-one thousand gas.''',
     T(0, '[h:Gas] = units of computation; every opcode has a fixed cost', size=34, color='black'),
     Tab(180, L(1) + 6, [480, 460], 50, [['Operation', 'Gas']] + [list(r) for r in OPS], color='blue', size=28, fills={(5, 1): 'yellow', (6, 1): 'yellow'}))
beat(p, '''Why gas? First, it stops infinite loops. Since nobody can predict whether any program will finish, the halting problem, every transaction sets a gas limit. If the gas runs out, the transaction is reverted, but the fee for the work done is still paid. Second, it stops spam, because every operation costs money. Third, it pays validators for their work.''',
     T(0, 'Why gas?', x=1160, y=L(2), size=32, font='bold', color='red'),
     T(0, '1. stops infinite loops', x=1160, y=L(3), size=29, color='black'), T(0, '   (halting problem -> gas limit)', x=1160, y=L(4), size=27, color='black'),
     T(0, '2. stops spam: every step costs', x=1160, y=L(5), size=29, color='black'), T(0, '3. pays the validators', x=1160, y=L(6), size=29, color='black'),
     T(11, '[r:Out of gas] -> all changes reverted, but the fee for the work done is [r:still paid]', size=31, color='black'),
     T(12, 'Storage is the most expensive: [h:avoid storing big data on chain] (use IPFS, ch 21)', size=31, color='black'),
     Stamp(1550, L(13) + 20, 'MOST ASKED', rot=-6))

p = page('EIP-1559 Transaction Fee: Numerical', 19)
tot, eth, burn, tip = gas_fee(**GAS)
beat(p, '''Since the London upgrade in 2021, Ethereum fees follow E I P 1559. The fee is gas used, times the base fee plus the priority fee. The base fee is set by the protocol for each block, and it's burned: destroyed forever. The priority fee, or tip, goes to the validator. You also set a max fee per gas; anything above what's needed is refunded.''',
     Box(180, L(0) - 8, 1540, 64, None, 'red', fill='pink'),
     T(0, '[k:Fee = gas used × (base fee + priority fee)]     base fee -> [r:burned];  tip -> validator', x=210, y=L(0) + 30, size=31, color='black'))
beat(p, f'''A plain transfer uses twenty-one thousand gas. Base fee twenty gway, tip two gway. Total: twenty-one thousand times twenty-two, which is four hundred sixty-two thousand gway, or zero point zero zero zero four six two E T H. Of that, twenty-one thousand times twenty: zero point zero zero zero four two E T H is burned, and zero point zero zero zero zero four two goes to the validator. If your max fee was thirty gway, you're refunded twenty-one thousand times eight: one hundred sixty-eight thousand gway.''',
     T(2, f'Transfer: gas used = {GAS["used"]:,}, base fee = {GAS["base"]} gwei, tip = {GAS["tip"]} gwei', size=31, color='black'),
     T(3, f'Fee = 21,000 × (20 + 2) = [h:{tot:,} gwei] = [h:{eth} ETH]', x=220, size=31, color='black'),
     T(4, f'Burned = 21,000 × 20 = 420,000 gwei = [r:{burn} ETH];    tip = 21,000 × 2 = [g:{tip:.6f} ETH] to the validator', x=220, size=29, color='black'),
     T(5, 'Max fee = 30 gwei -> refund = 21,000 × (30 - 22) = 168,000 gwei', x=220, size=29, color='black'))
beat(p, f'''How does the base fee change? Each block has a gas target, half of the block's gas limit. If a block is fuller than the target, the next base fee rises, by up to twelve point five percent. If it's emptier, it falls. Formula: new base fee equals old, times one plus, used minus target, over target, over eight. With base fee twenty: a completely full block, twice the target, gives twenty-two point five. An empty block gives seventeen point five. Exactly on target: it stays at twenty.''',
     T(7, 'Next base fee = base × ( 1 + (gas used - target) / target / 8 )      target = ½ of the block gas limit', size=30, color='black'),
     Tab(180, L(8) + 4, [460, 400, 400], 52, [['Block (base fee 20 gwei)', 'Change', 'Next base fee'], ['full (2 × target)', '+12.5%', f'{next_base(20, 2, 1):g} gwei'],
                                             ['exactly on target', '0%', f'{next_base(20, 1, 1):g} gwei'], ['empty', '-12.5%', f'{next_base(20, 0, 1):g} gwei']], color='blue', size=28),
     T(13, 'Busy network -> base fee climbs block by block -> some users wait -> demand falls (self-correcting)', size=29, color='green'),
     Stamp(1560, L(9), 'NUMERICAL', rot=-6))

p = page('Real Gas of Our Contracts (Measured)', 19)
DG = GASREP['deploy']; CG = GASREP['calls']; NM = dict(vote_first='vote (first)', vote_again_same='vote (later)'); CL = [(NM.get(k, k), f'{v:,}') for k, v in CG.items()] + [('', '')]
beat(p, f'''Here's something no textbook has: the real gas of the contracts we'll build in the skills chapters, measured with Foundry's gas report, using Solidity zero point eight point thirty-nine. Deploying is the most expensive: the simple storage contract costs about one hundred thirty-six thousand gas, the voting contract about five hundred thirty-nine thousand, our token about six hundred sixty-one thousand, and the N F T certificate about one point three million.''',
     T(0, 'Measured with [h:forge test --gas-report] (Foundry 1.10.1, solc 0.8.39), our 14 tests all pass', size=30, color='black'),
     Tab(180, L(1) + 6, [420, 260, 420], 50, [['Deploy contract', 'Gas', 'Fee at 22 gwei']] + [[k, f'{v:,}', f'{deploy_fee(v)[1]:.5f} ETH'] for k, v in DG.items()], color='blue', size=27))
beat(p, f'''Function calls are much cheaper. Setting a number: about forty-five thousand gas. A vote: seventy-two thousand for the very first vote, and fifty-five thousand later, because writing to a fresh storage slot costs more. A token transfer: about fifty-two thousand. Reading with get, a view function, costs about two thousand gas inside a transaction, but calling it from your app is free, because no transaction is needed.''',
     Tab(180, L(8) - 4, [280, 150, 300, 150], 46, [['Call', 'Gas', 'Call', 'Gas']] + [[*CL[i], *CL[i + 5]] for i in range(5)], color='black', size=26),
     T(0, 'view functions (get, balanceOf)', x=1120, y=L(9), size=29, color='green'), T(0, 'are [h:free] when called from an app', x=1120, y=L(10), size=29, color='green'),
     T(0, '(no transaction, no gas)', x=1120, y=L(11), size=29, color='green'),
     T(0, 'first vote costs more: it writes', x=1120, y=L(12) + 10, size=29, color='black'), T(0, 'fresh storage slots (20,000 each)', x=1120, y=L(13) + 10, size=29, color='black'))

# ===================================================================================== CH 20: SMART CONTRACTS, DAPPS & DAOS
p = chapter(20, 'Chapter twenty. Smart contracts, DApps and DAOs.')

p = page('Smart Contracts', 20)
beat(p, '''A smart contract is a program stored on the blockchain that runs automatically when its conditions are met. Nick Szabo coined the term in 1994, using a vending machine as the example: put in the right money, press a button, and you get your snack, with no shopkeeper. On a blockchain, the contract's code and data are public, its results are the same on every node, and once deployed, the code can't be changed.''',
     T(0, '[h:Smart contract]: a program on the blockchain that runs automatically when conditions are met', size=32, color='black'),
     T(1, 'Nick Szabo (1994): like a [h:vending machine]: right money + button -> snack, no shopkeeper', size=31, color='black'),
     *[x for i, (a, b) in enumerate([('Deterministic', 'same result on every node'), ('Immutable', 'code cannot change after deployment'), ('Transparent', 'anyone can read the code and data'),
                                     ('Autonomous', 'runs without a middleman'), ('Trustless', 'trust the code, not a person')]) for x in (T(3 + i, f'• {a}', x=200, size=31, font='bold', color='blue'),
                                                                                                                                   T(3 + i, b, x=520, size=31, color='black'))])
beat(p, '''The life cycle: write the code, in Solidity or Vyper for Ethereum. Compile it to bytecode and an A B I. Deploy it with a special transaction that has no to address: the contract gets its own address. Then users call its functions with transactions, which cost gas, or read it with view calls, which are free. Other platforms use other languages: Rust on Solana, chaincode in Go, Java or JavaScript on Hyperledger Fabric, and Move on Aptos and Sui.''',
     Flow(180, L(9), ['write\n(Solidity)', 'compile\n(bytecode + ABI)', 'deploy\n(tx with no "to")', 'call (gas) /\nread (free)'], w=330, h=96, gap=73, color='green', size=27),
     T(13, 'Languages: Solidity, Vyper (EVM) · Rust (Solana) · Go / Java / JS chaincode (Fabric) · Move (Aptos, Sui)', size=29, color='black'),
     Stamp(1550, L(5), 'DEFINE', rot=-6))

p = page('Oracles & Limits of Smart Contracts', 20)
beat(p, '''A big limitation: smart contracts can't see the outside world. A contract can't check the weather, a cricket score, or the price of gold by itself, because every node must get the same answer. The solution is an oracle: a service that brings outside data onto the chain. Chainlink is the best known, using many independent nodes. But this creates the oracle problem: the contract is only as trustworthy as its data source.''',
     T(0, 'Contracts [r:cannot see the outside world] (weather, prices, scores): all nodes must get the same answer', size=30, color='black'),
     Flow(260, L(1) + 20, ['real world\n(prices, weather)', 'oracle network\n(e.g. Chainlink)', 'smart contract'], w=380, h=96, gap=120, color='blue', size=28),
     T(4, '[h:Oracle problem]: a contract is only as trustworthy as its data source -> use many independent oracles', size=30, color='black'))
beat(p, '''Other limits. Bugs are permanent and public: in 2016, The DAO lost about sixty million dollars of ether to a reentrancy bug, which we'll recreate and fix in chapter thirty. In 2017, a bug in the Parity wallet library froze around five hundred thousand ether forever. Also: every step costs gas, all data is public, and the legal status of a contract is still unclear in many countries. That's why contracts must be tested and audited before deployment.''',
     Tab(180, L(6) + 6, [440, 1100], 54, [['Limitation', 'Example / fix'], ['Bugs are permanent', 'The DAO (2016): ~$60M lost to reentrancy -> we fix it in ch 30'],
                                         ['Library bugs', 'Parity wallet (2017): ~500,000 ETH frozen forever'], ['Gas cost', 'every step costs money; storage is expensive'],
                                         ['No privacy', 'all data is public on a public chain'], ['Legal status', 'unclear in many countries']], color='blue', size=28),
     T(14, 'Rule: [h:test + audit before deploying], because you cannot patch a deployed contract', size=30, color='red'))

p = page('DApps: Decentralized Applications', 20)
beat(p, '''A DApp, decentralized application, has a normal-looking front end, but its back end is a smart contract on the blockchain instead of a company server. The user's browser runs the web page. A wallet like MetaMask holds the keys and signs transactions. A library like ethers dot j s talks to the blockchain through an R P C node. Large files go to I P F S, and outside data comes from oracles. We build exactly this in chapter thirty-three.''',
     Box(180, 270, 300, 90, 'User', 'black', size=30), Box(560, 270, 340, 90, 'Web page\n(HTML + JS)', 'blue', size=28, fill='sky'), Box(980, 270, 340, 90, 'ethers.js', 'blue', size=28, fill='sky'),
     Box(560, 440, 340, 90, 'MetaMask\n(keys, signing)', 'red', size=28, fill='pink'), Box(1400, 270, 320, 90, 'Smart contract\n(blockchain)', 'green', size=28, fill='green'),
     Box(1400, 440, 320, 80, 'IPFS (files)', 'black', size=28), Box(1400, 560, 320, 80, 'Oracle (data)', 'black', size=28),
     Arr(484, 315, 556, 315), Arr(904, 315, 976, 315), Arr(1324, 315, 1396, 315), Arr(730, 364, 730, 436, 'red', 'sign', lx=40), Arr(1560, 364, 1560, 436, 'grey'),
     Arr(1720, 600, 1720, 364, 'grey', curve=-40))
beat(p, '''How is a DApp different from a normal app? No company server owns the back end, so it can't be switched off by one party. Users log in with their wallet, not a password. Every action that changes data is a signed transaction that costs gas. And all the logic is open source on the chain. The trade-off: slower, costs gas, and harder to update.''',
     Tab(180, L(9), [360, 580, 600], 52, [['', 'Normal app', 'DApp'], ['Back end', 'company server + database', 'smart contract on a blockchain'], ['Login', 'username + password', 'connect your wallet'],
                                         ['Changing data', 'free, instant', 'signed transaction, costs gas'], ['Control', 'one company', 'nobody can switch it off']], color='blue', size=28),
     Stamp(1000, 590, 'DIAGRAM', rot=-6))

p = page('DAOs: Decentralized Autonomous Organizations', 20)
beat(p, '''A DAO is an organisation run by smart contracts instead of managers. Its rules are code, its treasury is held by a contract, and decisions are made by members voting, usually with governance tokens: one token, one vote. The flow is: someone makes a proposal, token holders vote, and if it passes, the contract executes it automatically, often after a time lock delay, so people can react.''',
     T(0, '[h:DAO]: an organisation whose rules are smart contracts; members vote with governance tokens', size=32, color='black'),
     Flow(180, L(1) + 20, ['proposal', 'token holders\nvote', 'passed?\n(quorum)', 'time lock\n(delay)', 'contract\nexecutes'], w=270, h=96, gap=48, color='blue', size=27))
beat(p, '''Examples include Maker, now Sky, which governs a stablecoin, and the Uniswap and E N S DAOs. The first famous one, The DAO, in 2016, was hacked and led to the Ethereum and Ethereum Classic split. Advantages: transparent, global, and no single boss. Problems: low voter turnout, whales with many tokens can dominate, and the legal status is unclear. Some places, like Wyoming in the U S, now recognise DAOs as legal entities.''',
     Tab(180, L(5), [770, 770], 54, [['Advantages', 'Problems'], ['transparent rules and treasury', 'low voter turnout'], ['global, anyone can join', '"whales" with many tokens dominate'],
                                    ['no single boss', 'legal status unclear (Wyoming recognises DAO LLCs)'], ['automatic execution', 'bugs in governance code (The DAO, 2016)']], color='blue', size=28),
     T(11, 'Examples: MakerDAO (now Sky) · Uniswap DAO · ENS DAO · The DAO (2016, hacked -> ETH / ETC split)', size=30, color='black'),
     Stamp(1550, L(13), 'DEFINE', rot=-6))

# ===================================================================================== CH 21: TOKENS, DEFI & NFTS
p = chapter(21, 'Chapter twenty-one. Tokens, DeFi and NFTs.')

p = page('Coins, Tokens & Token Standards', 21)
beat(p, '''First, a coin is the native currency of its own blockchain, like Bitcoin or ether. A token is created by a smart contract on top of an existing chain. Ethereum tokens follow standards, so every wallet and exchange can handle them. E R C 20 is for fungible tokens, where every unit is identical, like money or points. Its six functions: total supply, balance of, transfer, approve, allowance, and transfer from, plus two events: Transfer and Approval.''',
     T(0, '[h:Coin]: native currency of its own chain (BTC, ETH).   [h:Token]: made by a smart contract on an existing chain', size=30, color='black'),
     Card(L(1) + 10, ['totalSupply()  ·  balanceOf(owner)  ·  transfer(to, amount)', 'approve(spender, amount)  ·  allowance(owner, spender)  ·  transferFrom(from, to, amount)',
                      'events:  Transfer(from, to, value)  ·  Approval(owner, spender, value)'], 'ERC-20 (fungible: every unit identical)', size=27, gap=44))
beat(p, '''E R C 721 is for non-fungible tokens, N F Ts: each token I D is unique, with an owner of, and a token U R I that points to its metadata. E R C 1155 handles many token types in one contract, great for games. And stablecoins are tokens that keep a steady price, usually one dollar: backed by real dollars, like U S D T and U S D C, or by crypto, like DAI. Algorithmic stablecoins can fail: TerraUSD collapsed in May 2022.''',
     Tab(180, L(6), [300, 560, 680], 54, [['Standard', 'Type', 'Key functions / use'], ['ERC-20', 'fungible tokens', 'balanceOf, transfer, approve: money, points'],
                                         ['ERC-721', 'non-fungible (NFT)', 'ownerOf(id), tokenURI(id): art, certificates'], ['ERC-1155', 'multi-token', 'many token types in one contract: games']],
         color='blue', size=28),
     T(11, '[h:Stablecoins] (≈ $1): fiat-backed USDT, USDC · crypto-backed DAI · algorithmic ones can fail (TerraUSD, May 2022)', size=29, color='black'),
     Stamp(1550, L(13), 'MOST ASKED', rot=-6))

p = page('DeFi & the AMM Formula: Numerical', 21)
k_, out0, spot, avg0 = amm_swap(AMM['x'], AMM['y'], AMM['dx']); _, out1, _, avg1 = amm_swap(**AMM)
beat(p, '''DeFi, decentralized finance, rebuilds financial services with smart contracts: lending and borrowing, like Aave; exchanges, like Uniswap; stablecoins; and derivatives. There's no bank: anyone with a wallet can use them. The heart of a decentralized exchange is the automated market maker, A M M. Instead of an order book, a pool holds two tokens, and keeps their product constant: x times y equals k.''',
     T(0, '[h:DeFi]: lending (Aave) · exchanges (Uniswap) · stablecoins · derivatives, with no bank', size=31, color='black'),
     Box(180, L(1) + 4, 1540, 64, None, 'red', fill='pink'),
     T(1, '[k:AMM (constant product):   x · y = k]     (x, y = amounts of the two tokens in the pool)', x=210, y=L(1) + 46, size=31, color='black'))
beat(p, f'''A numerical. A pool has one hundred E T H and two hundred thousand U S D C. So k is one hundred times two hundred thousand: twenty million. The spot price is two thousand U S D C per E T H. You sell ten E T H. Now x is one hundred ten, so y must become twenty million over one hundred ten: one hundred eighty-one thousand, eight hundred eighteen point one eight. You receive the difference: eighteen thousand, one hundred eighty-one point eight two U S D C. That's an average of one thousand eight hundred eighteen per E T H, not two thousand: a price impact of about nine percent, because your trade is large compared to the pool.''',
     T(3, f'Pool: x = {AMM["x"]:g} ETH, y = {AMM["y"]:,.0f} USDC  ->  k = 100 × 200,000 = [h:{k_:,.0f}];  spot price = {spot:,.0f} USDC/ETH', size=29, color='black'),
     T(4, 'Sell 10 ETH:  x = 110  ->  y = 20,000,000 / 110 = 181,818.18', x=220, size=30, color='black'),
     T(5, f'You get 200,000 - 181,818.18 = [h:{out0:,.2f} USDC]  ->  average {avg0:,.2f} per ETH (price impact ≈ {100 * (1 - avg0 / spot):.1f}%)', x=220, size=29, color='black'))
beat(p, f'''With the usual zero point three percent fee, only nine point nine seven E T H counts in the formula, so you get eighteen thousand, one hundred thirty-two point two two. The fee stays in the pool and pays the liquidity providers. DeFi also has unique tools, like flash loans, borrowed and repaid in one transaction, and unique risks: smart-contract bugs, oracle manipulation, and impermanent loss for liquidity providers.''',
     T(7, f'With 0.3% fee: 9.97 ETH counts -> y = 20,000,000 / 109.97 -> you get [h:{out1:,.2f} USDC]  (fee -> liquidity providers)', size=29, color='black'),
     T(9, 'Also: [h:flash loans] (borrow + repay in one transaction) · yield farming · liquid staking', size=30, color='black'),
     T(10, 'Risks: contract bugs · oracle manipulation · impermanent loss · scams ("rug pulls")', size=30, color='red'),
     Stamp(1560, L(12), 'NUMERICAL', rot=-6))

p = page('NFTs: Non-Fungible Tokens', 21)
beat(p, '''An N F T is a token that is unique: token number seven is not the same as token number eight. The blockchain stores the owner of each token I D, and a token U R I: a link to a small J S O N file of metadata, with a name, description and image link. The image itself is too big for the chain, so it's stored on I P F S, where the link is the file's hash, so it can't be swapped secretly.''',
     T(0, '[h:NFT]: a unique token; the chain stores [h:ownerOf(id)] and [h:tokenURI(id)]', size=33, color='black'),
     Flow(180, L(1) + 20, ['NFT contract\ntoken 7 -> owner', 'tokenURI(7) =\nipfs://Qm…', 'metadata JSON\n(name, image)', 'image on IPFS'], w=330, h=96, gap=73, color='blue', size=26),
     Card(L(4) + 4, ['{ "name": "Certificate #7",  "description": "Blockchain one-shot, TechVibe24",', '  "image": "ipfs://Qm…/cert7.png" }'], 'metadata.json', size=26, gap=40))
beat(p, '''N F Ts are used for digital art and collectibles, game items, event tickets, domain names like E N S, and certificates. A special kind is the soulbound token: it can't be transferred, so it proves something about you, like a degree. In chapter thirty-two, we'll build exactly that: a soulbound N F T certificate for students. And remember: owning an N F T doesn't automatically give you the copyright of the image.''',
     *Bul(8, '[h:Uses]: art · game items · tickets · ENS names · [h:certificates and degrees]', size=31),
     *Bul(9, '[h:Soulbound token]: cannot be transferred -> proves something about you (we build one in ch 32)', size=31),
     *Bul(10, '[r:Owning an NFT ≠ owning the copyright] of the image', size=31),
     Stamp(1550, L(12), 'DEFINE', rot=-6))
