// Runs the same calls as dapp/app.js, against a local test chain (anvil)
import { ethers } from "ethers";
import fs from "node:fs";
import { ABI } from "../dapp/abi.js";

const provider = new ethers.JsonRpcProvider("http://127.0.0.1:8545");
const art = JSON.parse(fs.readFileSync("out/Voting.sol/Voting.json", "utf8"));
const deployer = await provider.getSigner(0);
const factory = new ethers.ContractFactory(art.abi, art.bytecode.object, deployer);
const voting = await factory.deploy(["Alice", "Bob", "Carol"]);
await voting.waitForDeployment();
const address = await voting.getAddress();
console.log("deployed Voting at", address);

for (const [i, choice] of [[1, 1], [2, 1], [3, 0]]) {
  const c = new ethers.Contract(address, ABI, await provider.getSigner(i));
  const receipt = await (await c.vote(choice)).wait();
  const ev = c.interface.parseLog(receipt.logs[0]);
  console.log(`account ${i} voted for ${choice}; gas used ${receipt.gasUsed}; event ${ev.name}`);
}

const reader = new ethers.Contract(address, ABI, provider);
for (let i = 0; i < (await reader.count()); i++) {
  const p = await reader.proposals(i);
  console.log(`${p.name}: ${p.votes} votes`);
}

try {
  const c = new ethers.Contract(address, ABI, await provider.getSigner(1));
  await c.vote(2);
  console.log("ERROR: double vote was accepted");
  process.exit(1);
} catch (err) {
  console.log("double vote rejected:", err.reason);
}
