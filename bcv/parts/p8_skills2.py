# ===================================================================================== CH 31: SKILL 3 - ERC-20 TOKEN
p = chapter(31, 'Chapter thirty-one. Skill three: create your own E R C 20 token.')

p = page('Code: TechVibeToken.sol (ERC-20)', 31)
beat(p, '''Creating a token sounds hard, but with OpenZeppelin's audited library, it's fifteen lines. We import two contracts: E R C 20, which implements every function from chapter twenty-one, and Ownable, which gives us an owner and the only owner modifier. Our contract inherits both, using the word is.''',
     CodeFile(240, 'contracts/TechVibeToken.sol', 1, 15, size=24, gap=36),
     HLc(240, 36, 3, 5, 1200))
beat(p, f'''The constructor sets the name, TechVibe Token, and the symbol, T V T, and makes the deployer the owner. Then it mints one million tokens to the deployer. Why times ten to the power decimals? Tokens have no decimal point either: like wei, they use eighteen decimals by default. So one token is ten to the eighteen units, and one million tokens is ten to the twenty-four units. The mint function lets only the owner create more tokens later.''',
     HLc(240, 36, 7, 7, 1400, 'green'),
     T(12, 'decimals() = 18  ->  1 TVT = 10¹⁸ units;   supply = 1,000,000 × 10¹⁸ = [h:10²⁴ units]', size=31, color='black'),
     T(13, 'Measured: deploy [h:660,626 gas] (≈ 0.0145 ETH at 22 gwei);  transfer [h:51,603 gas]', size=30, color='black'),
     T(14, 'Never write ERC-20 logic yourself for real money: use audited OpenZeppelin code', size=29, color='green'),
     Stamp(1480, 110, 'SKILL 3', rot=-6))

p = page('Deploy & Use Your Token', 31)
TS = [('Deploy', 'Remix: paste TechVibeToken.sol (OpenZeppelin imports load automatically) -> compile -> Deploy'), ('Check', 'balanceOf(your address) -> 1000000000000000000000000 (10²⁴ = 1 million TVT)'),
      ('Transfer', 'transfer(friend, 100000000000000000000) = 100 TVT (100 × 10¹⁸)'), ('Approve', 'approve(shop, 50 × 10¹⁸): the shop may spend up to 50 TVT for you'),
      ('Spend', 'the shop calls transferFrom(you, bob, 30 × 10¹⁸) -> allowance left = 20 TVT'), ('Wallet', 'on Sepolia: MetaMask -> Import tokens -> paste the contract address -> TVT appears')]
beat(p, '''Let's use it. In Remix, paste the token contract; Remix downloads the OpenZeppelin imports automatically. Compile and deploy. Call balance of with your address: you'll see a one followed by twenty-four zeros: one million tokens. To send one hundred tokens to a friend, call transfer with one hundred followed by eighteen zeros.''',
     *[x for i, (a, b) in enumerate(TS[:3]) for x in (Box(180, 250 + 92 * i, 220, 70, f'{i + 1}. {a}', 'blue', size=28, fill='sky'), T(0, b, x=430, y=296 + 92 * i, size=27, color='black'))])
beat(p, '''Approve and transfer from is the pattern every exchange and DeFi app uses. You approve a spender, say a shop, for fifty tokens. The shop then calls transfer from to move thirty of your tokens to Bob. The allowance left is twenty. Our test checks exactly these numbers. On Sepolia, you can import the token into MetaMask using its contract address, and see your T V T balance in the wallet.''',
     *[x for i, (a, b) in enumerate(TS[3:]) for x in (Box(180, 526 + 92 * i, 220, 70, f'{i + 4}. {a}', 'green', size=28, fill='green'), T(0, b, x=430, y=572 + 92 * i, size=27, color='black'))],
     T(14, 'approve + transferFrom = how DEXs and DeFi apps move your tokens (only up to the allowance)', size=29, color='green'),
     Stamp(1480, 110, 'HANDS-ON', rot=-6))

p = page('Testing the Token', 31)
beat(p, '''Here are our token tests. Test supply and transfer checks eighteen decimals, the total supply of one million times ten to the eighteen, and a transfer of one hundred tokens to Alice. Test approve and transfer from: approve Alice for fifty, Alice moves thirty to Bob, and twenty is left.''',
     CodeFile(240, 'test/Tokens.t.sol', 20, 39, size=21, gap=27),
     HLc(240, 27, 0, 14, 1060))
beat(p, '''And test only owner mints: when Alice, who isn't the owner, tries to mint, it must revert with OpenZeppelin's custom error, Ownable unauthorized account. All five token tests passed in our run.''',
     HLc(240, 27, 15, 5, 1500, 'green'),
     Out(866, ['[PASS] testSupplyAndTransfer()   [PASS] testApproveAndTransferFrom()   [PASS] testOnlyOwnerMints()',
               '[PASS] testIssueCertificate()   [PASS] testCertificateIsSoulbound()   ->  Suite result: ok. 5 passed'], 'forge test (our CI run)', size=21, gap=32),
     Stamp(1480, 110, 'TESTED', rot=-6))

# ===================================================================================== CH 32: SKILL 3 - NFT CERTIFICATE
p = chapter(32, 'Chapter thirty-two. Skill three continued: a soulbound N F T certificate.')

p = page('Code: StudentCertificate.sol (ERC-721)', 32)
beat(p, '''Now a useful N F T: a certificate that a college could give to its students. We use OpenZeppelin's E R C 721 with U R I storage, so each token can have its own metadata link, plus Ownable. Next I D starts at one. The issue function, only for the owner, the college, takes the next I D, safely mints that N F T to the student, and sets its token U R I, a link to the metadata J S O N on I P F S.''',
     CodeFile(240, 'contracts/StudentCertificate.sol', 1, 24, size=21, gap=28),
     HLc(240, 28, 8, 10, 1360))
beat(p, '''And here's the trick that makes it soulbound. In OpenZeppelin version five, every mint, transfer and burn goes through one internal function, update. We override it: let the normal logic run, then require that the from address is zero, which means a mint, or the to address is zero, which means a burn. Any normal transfer from one person to another reverts with: Soulbound, cannot transfer. So a certificate can never be sold or faked by moving it.''',
     HLc(240, 28, 18, 5, 1500, 'green'),
     T(14, 'from == 0 -> mint ✓   to == 0 -> burn ✓   anything else -> [r:revert "Soulbound: cannot transfer"]', size=29, color='black'),
     Stamp(1480, 110, 'SKILL 3', rot=-6))

p = page('Metadata, IPFS & Issuing a Certificate', 32)
beat(p, '''To issue a real certificate: first, design the certificate image and upload it to I P F S, using a pinning service or I P F S Desktop. You get a content I D, a C I D, which is the hash of the file. Then write the metadata J S O N, with the name, description, the image link, and attributes like the course and grade. Upload that too, and you get a second C I D.''',
     Flow(180, 250, ['certificate image', 'upload to IPFS\n-> image CID', 'metadata JSON\n(with image CID)', 'upload -> JSON CID', 'issue(student,\n"ipfs://<JSON CID>")'],
          w=270, h=96, gap=47, color='blue', size=24),
     Card(L(4) + 4, ['{ "name": "Blockchain One-Shot Certificate #1",', '  "description": "Completed the Blockchain Technology one-shot (TechVibe24)",',
                     '  "image": "ipfs://<image CID>",', '  "attributes": [ { "trait_type": "Course", "value": "Blockchain" },', '                  { "trait_type": "Grade", "value": "A" } ] }'],
          'metadata.json', size=25, gap=38))
beat(p, '''Now, from the owner account, call issue with the student's address and ipfs colon slash slash plus the J S O N C I D. Anyone can now verify: owner of one returns the student, and token U R I of one returns the metadata link. If the student tries to transfer it, it fails. Our tests confirm both.''',
     Out(L(11) - 6, ['[PASS] testIssueCertificate()      -> id 1, ownerOf(1) = alice, tokenURI(1) = "ipfs://QmExampleCertificate"',
                     '[PASS] testCertificateIsSoulbound() -> alice\'s transfer reverts: "Soulbound: cannot transfer"'], 'forge test (our CI run)', size=22, gap=34),
     T(14, 'Measured: issue() = [h:103,487 gas];  deploy = 1,298,411 gas.   Verify: ownerOf(1), tokenURI(1)', size=28, color='black'))

# ===================================================================================== CH 33: SKILL 4 - WEB3 DAPP
p = chapter(33, 'Chapter thirty-three. Skill four: a Web3 DApp with MetaMask.')

p = page('The DApp: Files & Flow', 33)
beat(p, '''Skill four: a real DApp, a class voting web page that talks to our Voting contract through MetaMask. It's just three files, and no build tools: index dot html for the page, a b i dot j s listing the contract functions we use, and app dot j s with the logic. We load ethers version six directly from a C D N.''',
     Tab(180, 236, [300, 1240], 54, [['File', 'What it does'], ['index.html', 'the page: Connect button, account line, list of proposals, status line'],
                                    ['abi.js', 'the contract functions the page uses (human-readable ABI)'], ['app.js', 'connect MetaMask, read proposals (free), send votes (transactions)']], color='blue', size=28),
     CodeFile(L(5) - 6, 'dapp/abi.js', 1, 8, size=22, gap=30))
beat(p, '''There are two paths. Reading, like count and proposals, is a free call to a node: no popup. Writing, like vote, needs a signed transaction: MetaMask pops up, shows the gas fee, and you confirm. Then the page waits for the block, and the contract emits the Voted event, which updates every open page live.''',
     Box(180, 850, 300, 80, 'Web page', 'blue', size=28, fill='sky'), Box(620, 800, 330, 70, 'read: call (free)', 'green', size=26, fill='green'),
     Box(620, 900, 330, 70, 'write: MetaMask signs', 'red', size=26, fill='pink'), Box(1100, 850, 330, 80, 'Voting contract', 'black', size=28),
     Arr(484, 872, 616, 835), Arr(484, 908, 616, 935), Arr(954, 835, 1096, 872), Arr(954, 935, 1096, 908),
     T(0, 'Voted event -> live update', x=1460, y=900, size=26, color='green'),
     Stamp(1480, 110, 'SKILL 4', rot=-6))

p = page('Code: app.js (Connect & Read)', 33)
beat(p, '''App dot j s. Line one imports ethers from the C D N, line two our A B I. Paste your deployed contract's address on line four. Connect checks that MetaMask exists. Browser provider wraps MetaMask; get signer makes MetaMask ask permission to connect. We show the account and chain I D, create the contract object with the signer, and subscribe to the Voted event for live updates.''',
     CodeFile(240, 'dapp/app.js', 1, 32, size=20, gap=23),
     HLc(240, 23, 7, 10, 1500))
beat(p, '''Load clears the list, asks the contract how many proposals exist, then reads each one: name and votes. These are view calls, free, with no MetaMask popup. For each proposal, it adds a list item with a Vote button.''',
     HLc(240, 23, 18, 14, 1100, 'green'))

p = page('Code: app.js (Vote) & index.html', 33)
beat(p, '''Vote calls the contract's vote function. This is a write, so MetaMask pops up with the gas fee. Once you confirm, we get the transaction hash immediately, and show: waiting for the block. tx dot wait resolves when the transaction is included in a block. Then we show: vote confirmed, and reload. If anything fails, for example you already voted, we show the reason from the contract's require message.''',
     CodeFile(240, 'dapp/app.js', 34, 46, size=23, gap=32),
     HLc(240, 32, 1, 10, 1300))
beat(p, '''The page itself is tiny: a heading, a connect button, a line for the account, an ordered list for the proposals, a status line, and the script tag with type module, so we can use imports.''',
     CodeFile(726, 'dapp/index.html', 7, 14, size=22, gap=27))

p = page('Run the DApp: Step by Step', 33)
RUN = [('Deploy', 'Remix: Voting.sol, constructor ["Alice","Bob","Carol"], env MetaMask on Sepolia (or local anvil)'), ('Address', 'copy the deployed address -> paste into ADDRESS in app.js'),
       ('Serve', 'in the dapp folder:  python -m http.server 8000   (MetaMask does not work on file://)'), ('Open', 'http://localhost:8000 -> Connect MetaMask -> the 3 proposals appear'),
       ('Vote', 'click Vote -> MetaMask shows the gas -> Confirm -> "Vote confirmed!"'), ('Cheat?', 'vote again -> the page shows "Already voted" (from require)')]
beat(p, '''Let's run it. Deploy Voting dot sol with three names, from Remix using MetaMask on Sepolia, or on a local anvil chain. Copy its address into app dot j s. MetaMask doesn't work on pages opened as files, so serve the folder with python dash m http dot server, and open localhost port eight thousand. Click connect, and the three proposals appear. Click vote, confirm in MetaMask, and you'll see: vote confirmed. Try to vote again, and the page shows: already voted.''',
     *[x for i, (a, b) in enumerate(RUN) for x in (Box(180, 240 + 80 * i, 210, 62, f'{i + 1}. {a}', 'blue' if i < 4 else 'green', size=26, fill='sky' if i < 4 else 'green'),
                                                    T(0, b, x=410, y=282 + 80 * i, size=26, color='black'))])
beat(p, '''To make sure this really works, we ran the exact same calls automatically against a local test chain. Here's the real output: the contract deployed at the standard first anvil address. Three accounts voted, with the gas used for each. The final counts: Alice one, Bob two, Carol zero. And the double vote was rejected with: already voted.''',
     Out(L(11) - 22, ['deployed Voting at 0x5FbDB2315678afecb367f032d93F642f64180aa3', 'account 1 voted for 1; gas used 71989  ·  account 2 voted for 1; gas used 54889',
                      'account 3 voted for 0; gas used 71977  ·  Alice: 1 votes, Bob: 2 votes, Carol: 0 votes', 'double vote rejected: Already voted'],
         'scripts/dapp_flow.mjs on anvil (our CI run)', size=22, gap=32),
     Stamp(1480, 110, 'TESTED', rot=-6))
