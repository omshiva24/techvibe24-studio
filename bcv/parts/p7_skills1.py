# ===================================================================================== CH 28: SKILL 1 - PYTHON BLOCKCHAIN
SAMPLE = open(os.path.join(HERE, 'code', 'python', 'sample_output.txt')).read().strip().split('\n')
p = chapter(28, 'Now the skills block. Chapter twenty-eight. Skill one: build a blockchain in Python.')

p = page('Skill 1: The Plan', 28)
beat(p, '''Welcome to the skills part. Everything from here was run and tested, and the full code is linked in the description. In skill one, we build a real blockchain from scratch in about eighty lines of Python, with no extra libraries. You only need Python three, from python dot org. Create a file called blockchain dot p y, and type along with me.''',
     T(0, 'Skill 1: a working blockchain in [h:about 80 lines of Python], no extra libraries', size=33, color='black'),
     Tab(180, L(1) + 6, [520, 560, 460], 54, [['We build', 'Theory it uses', 'Chapter'], ['sha256(text)', 'hash functions', '5'], ['merkle_root(txs)', 'Merkle trees', '6'],
                                             ['Block + mine()', 'block header, proof of work', '2, 12'], ['Blockchain + is_valid()', 'chain links, immutability', '2'], ['tamper test', 'tamper evidence', '2']],
         color='blue', size=28))
beat(p, '''Here's the plan, and you can see how every piece maps to a theory chapter. A SHA-256 helper, from chapter five. A Merkle root function, from chapter six. A Block class with a header and proof-of-work mining, from chapters two and twelve. A Blockchain class that links blocks and validates the whole chain. And finally, we'll try to cheat, and watch the chain catch us.''',
     Card(L(8) + 6, ['1. Install Python 3 (python.org)   ->   check:  python --version', '2. Create a folder, make a file  blockchain.py', '3. Type the code (next pages)   ->   run:  python blockchain.py'],
          'setup (Windows, Mac or Linux)', size=27, gap=46, fill='green', color='green', lab_color='green'),
     Stamp(1480, 110, 'SKILL 1', rot=-6))

p = page('Python 1: Hashing & the Merkle Root', 28)
beat(p, '''Lines one to six. We import three built-in modules: hashlib for SHA-256, json to turn the block header into text, and time for timestamps. The sha256 function takes text, encodes it to bytes, and returns the hex digest: sixty-four hex characters, exactly as in chapter five.''',
     CodeFile(250, 'python/blockchain.py', 1, 15, size=25, gap=38),
     HLc(250, 38, 4, 2, 760))
beat(p, '''Lines nine to fifteen: the Merkle root. First, hash every transaction: these are the leaves. If the list is empty, we hash an empty string. Then, while more than one hash remains: if the count is odd, copy the last hash, the Bitcoin rule. Then hash each pair together, and repeat. When one hash is left, that's the root. This is the tree you built by hand in chapter six.''',
     HLc(250, 38, 8, 7, 1100, 'green'),
     T(13, 'leaves = hash of each transaction;  [h:odd count -> copy the last];  hash pairs until [h:one root] (ch 6)', size=29, color='black'),
     T(14, 'Same idea as Bitcoin (which uses double SHA-256 and binary concatenation)', size=27, color='green'))

p = page('Python 2: The Block & Proof of Work', 28)
beat(p, '''Lines eighteen to thirty-four: the Block class. Each block stores its index, a timestamp, its list of transactions, their Merkle root, the previous block's hash, the difficulty, and a nonce starting at zero. The header method packs the six header fields into a J S O N string, just like the real block header in chapter two, and compute hash hashes it.''',
     CodeFile(250, 'python/blockchain.py', 18, 40, size=21, gap=28),
     HLc(250, 28, 11, 6, 1000))
beat(p, '''Lines thirty-six to forty: mining, proof of work. The target is a string of zeros, as many as the difficulty. While the hash doesn't start with that many zeros, add one to the nonce and hash again. It's exactly the nonce search we did by hand in chapter twelve. With difficulty four, it takes tens of thousands of tries on average.''',
     HLc(250, 28, 18, 5, 1000, 'green'),
     T(14, 'mine(): nonce = 0, 1, 2, ... until the hash starts with "0000"  (difficulty 4 -> about 16⁴ = 65,536 tries)', size=27, color='black'))

p = page('Python 3: The Blockchain Class', 28)
beat(p, '''Lines forty-three to fifty-nine: the Blockchain class. When it's created, it makes the genesis block, block zero, with a previous hash of sixty-four zeros, mines it, and starts the chain. Add transaction just adds a text like Alice arrow Bob colon five to the pending list: our simple mempool.''',
     CodeFile(250, 'python/blockchain.py', 43, 59, size=24, gap=34),
     HLc(250, 34, 1, 9, 1100))
beat(p, '''Mine block creates a new block, with the next index, all pending transactions, and the hash of the last block in the chain. That one line is the chain link. Then it mines the block, appends it, and clears the pending list. In a real network, miners would also broadcast the block, and other nodes would check it before accepting it.''',
     HLc(250, 34, 11, 6, 1400, 'green'),
     T(13, '[h:self.chain[-1].hash] = the link to the previous block (ch 2).  Real nodes also broadcast + verify blocks.', size=28, color='black'))

p = page('Python 4: Validating the Chain', 28)
beat(p, '''Lines sixty-one to seventy-one: is valid. For every block after the genesis, we run four checks. One: recompute the Merkle root from the transactions; if it differs, a transaction was changed. Two: recompute the hash; if it differs, the header was changed. Three: check the proof of work. Four: check that the previous-hash field matches the actual hash of the block before. Any failure means the chain was tampered with.''',
     CodeFile(250, 'python/blockchain.py', 61, 71, size=25, gap=36),
     Tab(180, L(9) + 10, [140, 640, 760], 50, [['Check', 'Catches', 'Theory'], ['1', 'a changed transaction', 'Merkle root (ch 6)'], ['2', 'a changed header', 'hash fingerprint (ch 5)'],
                                              ['3', 'a block without work', 'proof of work (ch 12)'], ['4', 'a broken or reordered chain', 'hash links (ch 2)']], color='blue', size=27))

p = page('Python 5: Run It & Try to Cheat', 28)
beat(p, f'''The main part: create a blockchain with difficulty four. Add two transactions, mine a block. Add one more, mine another. Print each block, and check validity. Then we try to cheat: change the first transaction in block one so Alice pays Bob five hundred instead of five, and check again.''',
     CodeFile(250, 'python/blockchain.py', 74, 85, size=23, gap=32))
beat(p, f'''Here's the real output. Each line shows the block index, the nonce found, the start of the hash, and the start of the previous hash. Look: every hash starts with four zeros, that's the proof of work. And each block's previous hash equals the hash of the block above it: the chain. Valid: true. After tampering: valid: false, because the Merkle root no longer matches. Your nonces and hashes will be different, because the timestamps are different. That's normal.''',
     Out(L(9) + 6, SAMPLE, 'output (python blockchain.py)', size=24, gap=36),
     T(14, '[h:Your nonces and hashes will differ] (different timestamps): every hash still starts with 0000', size=28, color='green'),
     Stamp(1480, 110, 'TESTED', rot=-6))

p = page('Skill 1: Level Up (Practice Tasks)', 28)
TASKS = [('Signatures', 'sign each transaction with ECDSA keys (pip install ecdsa); reject bad signatures', '7, 9'),
         ('Coinbase reward', 'first transaction of each block pays the miner a reward', '11'), ('Balances', 'reject a transaction if the sender has too little', '11'),
         ('Difficulty adjustment', 'change difficulty to keep a target block time', '12'), ('Save to disk', 'store the chain as JSON and reload it', '2'),
         ('Network of nodes', 'Flask API: /mine, /chain, /tx; several nodes + longest-chain rule', '13, 15')]
beat(p, '''Now make it yours. These six upgrades turn this into a strong resume project, and each one practises a theory chapter. Add E C D S A signatures to transactions. Add a coinbase reward for the miner. Track balances and reject overspending. Adjust the difficulty to keep a target block time. Save the chain to disk. And the big one: wrap it in a small Flask web A P I, run three nodes, and implement the longest chain rule. Push it to GitHub and put it on your resume.''',
     Tab(180, 236, [360, 960, 220], 58, [['Upgrade', 'What to do', 'Chapter']] + [list(r) for r in TASKS], color='blue', size=27),
     T(9, '[h:Resume project]: "Built a proof-of-work blockchain with signatures, rewards and a multi-node REST API in Python"', size=29, color='black'),
     Stamp(1560, L(11), 'PRACTICE', rot=-6))

# ===================================================================================== CH 29: SKILL 2 - SOLIDITY BASICS
p = chapter(29, 'Chapter twenty-nine. Skill two: Solidity basics in Remix.')

p = page('Your Web3 Toolkit', 29)
TOOLS = [('Remix IDE', 'remix.ethereum.org: write, compile, deploy in the browser', 'no install, start here'), ('MetaMask', 'browser wallet: holds keys, signs transactions', 'ch 14, 33'),
         ('Sepolia testnet', 'free test ETH from a faucet; chain ID 11155111', 'practice safely'), ('Foundry', 'forge (build, test), anvil (local chain), cast (CLI)', 'professional testing'),
         ('Hardhat', 'JavaScript alternative to Foundry', 'optional'), ('OpenZeppelin', 'audited contract library (ERC-20, ERC-721, Ownable)', 'ch 31, 32'),
         ('ethers.js', 'JavaScript library to talk to contracts', 'ch 33'), ('Etherscan', 'block explorer: see transactions, verify code', 'sepolia.etherscan.io')]
beat(p, '''Here's the toolkit for skills two to four. We start with Remix, a free I D E that runs in the browser: nothing to install. MetaMask is the wallet. Sepolia is the test network where the E T H is free and worthless, perfect for practice. Its planned shutdown was postponed, and it's still the recommended test network for apps. If it's ever replaced, the steps stay the same on its successor.''',
     Tab(180, 236, [330, 860, 350], 54, [['Tool', 'What it does', 'Use']] + [list(r) for r in TOOLS[:4]], color='blue', size=27))
beat(p, '''For professional work, we use Foundry: forge builds and tests contracts, anvil runs a local blockchain, and cast talks to chains from the terminal. All our tests were run with Foundry. OpenZeppelin gives audited building blocks, so you don't write tokens from scratch. Ethers dot j s connects web pages to contracts. And Etherscan lets you look at every transaction. One safety rule: use a separate MetaMask account for testing, and never put real money in it.''',
     Tab(180, 236 + 5 * 54, [330, 860, 350], 54, [list(r) for r in TOOLS[4:]], color='blue', size=27, hdr=False),
     T(14, '[r:Safety]: use a separate test account; never share a seed phrase; never use real ETH for practice', size=29, color='black'))

p = page('Solidity in One Page', 29)
TYP = [('uint256 / int256', 'whole numbers (no decimals!)', 'uint256 count = 5;'), ('bool', 'true / false', 'bool open = true;'), ('address', '20-byte account', 'address owner = msg.sender;'),
       ('string / bytes32', 'text / fixed bytes', 'string name = "Alice";'), ('mapping', 'key -> value table', 'mapping(address => uint256) balances;'),
       ('struct / array', 'custom type / list', 'Proposal[] proposals;')]
beat(p, '''Solidity in one page. It looks like JavaScript, but it's statically typed and compiled. There are no decimal numbers: money is counted in wei, the smallest unit. The main types: unsigned integers, uint two fifty-six, booleans, addresses, strings, mappings, which are like hash tables, and structs and arrays.''',
     Tab(180, 236, [330, 470, 740], 50, [['Type', 'Meaning', 'Example']] + [list(r) for r in TYP], color='blue', size=26))
beat(p, '''Functions have visibility: public, external, internal, or private. They can be view, which only reads; pure, which doesn't even read; or payable, which can receive E T H. Inside, you get global variables: message dot sender is who called, message dot value is the E T H sent, and block dot timestamp is the time. Require checks a condition and reverts everything if it fails. Events write logs that apps can listen to. And modifiers wrap functions with checks, like only owner.''',
     Tab(180, L(8) - 4, [400, 1140], 48, [['Keyword', 'Meaning'], ['public / external / internal / private', 'who can call the function'],
                                         ['view / pure / payable', 'reads only / no state at all / can receive ETH'], ['msg.sender, msg.value, block.timestamp', 'caller, ETH sent (wei), block time'],
                                         ['require(cond, "msg")', 'if false: revert all changes, refund unused gas'], ['event + emit', 'logs that apps can listen to (cheap)'],
                                         ['modifier', 'reusable check, e.g. onlyOwner']], color='black', size=25),
     Stamp(1480, 110, 'CHEAT SHEET', rot=-6))

p = page('Code: SimpleStorage.sol', 29)
beat(p, '''Our first contract. Line one is the license. Line two, the pragma: which compiler versions are allowed; we tested with zero point eight point thirty-nine. Then the contract. Number is a state variable, stored permanently on the blockchain. Owner is public, so Solidity creates a free getter function for it. The event NumberChanged will be logged every time the number changes. The constructor runs once, at deployment, and saves who deployed it.''',
     CodeFile(240, 'contracts/SimpleStorage.sol', 1, 22, size=22, gap=30),
     HLc(240, 30, 3, 9, 900))
beat(p, '''Set changes the number, so it's a transaction: it costs gas, about forty-five thousand in our measurement, and it emits the event. Get is marked view: it only reads, so calling it from outside is free and instant. That's the most important idea in Ethereum development: writes cost gas and need a transaction; reads are free.''',
     HLc(240, 30, 13, 8, 1100, 'green'),
     T(14, '[h:Write] = transaction, costs gas (set: 44,948 gas measured).   [h:Read] (view) = free, instant.', size=29, color='black'))

p = page('Remix Step by Step', 29)
RS = [('Open', 'remix.ethereum.org -> File explorer -> new file SimpleStorage.sol -> paste the code'), ('Compile', 'Solidity compiler tab -> version 0.8.x -> Compile (green tick = OK)'),
      ('Deploy', 'Deploy & run tab -> Environment: [h:Remix VM] (free test accounts with 100 ETH) -> Deploy'),
      ('Write', 'expand the contract -> set: 42 -> transact -> the console shows the transaction, gas, and the log'),
      ('Read', 'click get -> 42 (a call: no transaction, no gas);  click owner -> your test address'),
      ('Real testnet', 'MetaMask on [h:Sepolia] + faucet ETH -> Environment: MetaMask (injected provider) -> Deploy -> confirm')]
beat(p, '''Let's run it in Remix. Open remix dot ethereum dot org. Create a file, SimpleStorage dot sol, and paste the code. In the Solidity compiler tab, pick a zero point eight version and compile; a green tick means success. In the deploy and run tab, choose the Remix V M environment: it gives you test accounts with one hundred fake E T H each. Click deploy.''',
     *[x for i, (a, b) in enumerate(RS[:3]) for x in (Box(180, 250 + 92 * i, 220, 70, f'{i + 1}. {a}', 'blue', size=28, fill='sky'), T(0, b, x=430, y=296 + 92 * i, size=28, color='black'))])
beat(p, '''Now expand the deployed contract. Type forty-two next to set, and click it. The console shows a transaction, the gas used, and the NumberChanged log. Click get: it returns forty-two, with no transaction at all. When you're comfortable, switch to the real test network: put MetaMask on Sepolia, get free test E T H from a faucet, choose MetaMask as the environment, and deploy. Then search your contract address on sepolia dot etherscan dot i o.''',
     *[x for i, (a, b) in enumerate(RS[3:]) for x in (Box(180, 526 + 92 * i, 220, 70, f'{i + 4}. {a}', 'green' if i < 2 else 'red', size=28, fill='green' if i < 2 else 'pink'),
                                                       T(0, b, x=430, y=572 + 92 * i, size=28, color='black'))],
     T(14, 'Then look up your contract on [h:sepolia.etherscan.io]: every transaction is public', size=29, color='green'),
     Stamp(1580, 230, 'HANDS-ON', rot=-6))

p = page('Code: Bank.sol (Payable & Safe Withdraw)', 29)
beat(p, '''A second contract that handles real E T H: a bank. Balances is a mapping from address to amount. Deposit is payable, so it can receive E T H. It requires message dot value to be more than zero, adds it to the sender's balance, and emits an event.''',
     CodeFile(240, 'contracts/Bank.sol', 1, 23, size=22, gap=29),
     HLc(240, 29, 9, 5, 860))
beat(p, '''Withdraw is where people make mistakes, so we follow the checks, effects, interactions pattern. One, checks: require enough balance. Two, effects: subtract the balance first. Three, interaction: only then send the E T H, using call, and require that it succeeded. Why call, and not transfer? Since Solidity zero point eight point thirty-one, transfer and send are deprecated, and they'll be removed in version zero point nine. And the order matters a lot, as you'll see in the next chapter.''',
     HLc(240, 29, 15, 7, 1500, 'green'),
     T(14, '[h:checks -> effects -> interactions];  use call{value: ...}: transfer() / send() deprecated since 0.8.31', size=28, color='black'))

# ===================================================================================== CH 30: SKILL 2 - VOTING & TESTING
p = chapter(30, 'Chapter thirty. Skill two continued: a voting contract, testing, and a real hack.')

p = page('Code: Voting.sol (Part 1)', 30)
beat(p, '''Now a real project: a class voting contract. A struct called Proposal groups a name and a vote count. Proposals is an array of them, and public, so it gets a free getter. Has voted is a mapping that remembers who already voted. The chairperson is immutable: set once in the constructor, and cheaper to read. Open starts as true.''',
     CodeFile(240, 'contracts/Voting.sol', 1, 27, size=22, gap=27),
     HLc(240, 27, 4, 9, 560))
beat(p, '''The event Voted logs every vote, and indexed fields can be searched by apps. The modifier only chair checks that the caller is the chairperson; the underscore means: now run the function body. The constructor takes a list of names and creates one proposal for each, with zero votes.''',
     HLc(240, 27, 14, 13, 1100, 'green'))

p = page('Code: Voting.sol (Part 2)', 30)
beat(p, '''Vote is the heart. Three checks: voting must be open, the sender must not have voted already, and the proposal number must exist. Then the effects: mark the sender as voted, add one vote, and emit the event. Close can only be called by the chairperson, thanks to the modifier.''',
     CodeFile(240, 'contracts/Voting.sol', 29, 53, size=21, gap=26),
     HLc(240, 26, 0, 12, 1000))
beat(p, '''Count returns the number of proposals, and winner loops through them and returns the name and votes of the leader. Both are view functions, so apps can call them for free. In our measurement, the first vote cost about seventy-two thousand gas, and later votes about fifty-five thousand.''',
     HLc(240, 26, 13, 11, 1300, 'green'),
     T(14, 'Measured: first vote [h:71,989 gas], later votes [h:54,889 gas]; count() and winner() are free views', size=28, color='black'))

p = page('Testing with Foundry', 30)
beat(p, '''Professional developers never deploy untested code. With Foundry, tests are written in Solidity too. Install it with the one-line script from getfoundry dot s h, then foundryup. Forge init creates a project. Here's our test: set up deploys the voting contract with three names. In test vote and winner, v m dot prank pretends the next call comes from address one, then two, then three. Two votes go to Bob, one to Alice, and we assert that Bob wins with two votes.''',
     Card(236, ['curl -L https://foundry.paradigm.xyz | bash  &&  foundryup', 'forge init voting  &&  cd voting', 'forge build   ·   forge test -vv   ·   forge test --gas-report'],
          'terminal', size=25, gap=38, fill='grey', color='black', lab_color='black'),
     CodeFile(L(4) - 4, 'test/Voting.t.sol', 19, 38, size=22, gap=27, w=980))
beat(p, '''Test no double voting starts pretending to be address one, votes once, and then expects the second vote to revert with the message Already voted. This is how you prove your require checks really work. Running forge test gives the result on the right: every test passed.''',
     Out(L(4) - 4, ['[PASS] testNoDoubleVoting()', '[PASS] testOnlyChairCanClose()', '[PASS] testSimpleStorage()', '[PASS] testVoteAndWinner()', 'Suite result: ok. 4 passed; 0 failed'],
         'forge test (our CI run)', x=1200, w=520, size=21, gap=34),
     Stamp(1480, 110, 'TESTED', rot=-6))

p = page('Hack Lab: Recreating The DAO Attack', 30)
beat(p, '''Now the most famous bug in blockchain history: reentrancy, behind The DAO hack of 2016. Here's a vulnerable bank. Look at withdraw: it sends the E T H first, and only sets the balance to zero after. The comment says it: too late. Don't ever write this. It's only here so you can see the attack.''',
     CodeFile(236, 'contracts/security/VulnerableBank.sol', 12, 18, size=21, gap=28, label='VulnerableBank.sol: withdraw() (DO NOT USE)'),
     CodeFile(510, 'contracts/security/Attacker.sol', 16, 25, size=21, gap=28, label='Attacker.sol', w=1180))
beat(p, '''The attacker deposits one E T H and calls withdraw. The bank sends one E T H, which triggers the attacker's receive function. Receive calls withdraw again, before the bank has zeroed the balance, so the bank still thinks the attacker has one E T H, and sends it again. And again, until the bank is empty. In our test, a victim deposited ten E T H; the attacker ended with eleven: their own one plus all ten stolen. Even Foundry's built-in linter flagged this line automatically.''',
     Out(870, ['[PASS] testVulnerableBankIsDrained()  -> bank balance 0, attacker 11 ETH (10 stolen + 1 own)', 'forge lint: warning[reentrancy-eth] VulnerableBank.sol:15'],
         'forge test + lint (our CI run)', size=21, gap=32, fill='pink', color='red'))
beat(p, '''Now the same attack on our safe Bank from the last chapter. Because it subtracts the balance before sending, the re-entered withdraw fails the balance check, the whole transaction reverts, and the victim's ten E T H stay safe. Test passed. That's why checks, effects, interactions is the first rule of smart contract security.''',
     T(0, 'Same attack on our safe Bank:', x=1395, y=L(6) + 10, size=24, color='black'), T(0, '[g:[PASS]] the attack reverts,', x=1395, y=L(7) + 10, size=24, color='black'),
     T(0, 'the victim keeps all 10 ETH', x=1395, y=L(8) + 10, size=24, color='black'), T(0, 'Fix = [h:checks-effects-', x=1395, y=L(9) + 10, size=24, color='black'),
     T(0, '[h:interactions] (ch 29)', x=1395, y=L(10) + 10, size=24, color='black'),
     Stamp(1480, 110, 'HACK LAB', rot=-6))
