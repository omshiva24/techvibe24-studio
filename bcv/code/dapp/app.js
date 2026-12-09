import { ethers } from "https://cdn.jsdelivr.net/npm/ethers@6.17.0/dist/ethers.min.js";
import { ABI } from "./abi.js";

const ADDRESS = "PASTE_YOUR_VOTING_CONTRACT_ADDRESS";
const $ = (id) => document.getElementById(id);
let contract;

async function connect() {
  if (!window.ethereum) return ($("status").textContent = "Please install MetaMask");
  const provider = new ethers.BrowserProvider(window.ethereum);
  const signer = await provider.getSigner();           // MetaMask asks to connect
  const { chainId } = await provider.getNetwork();
  $("account").textContent = `${await signer.getAddress()} (chain ${chainId})`;
  contract = new ethers.Contract(ADDRESS, ABI, signer);
  contract.on("Voted", () => load());                  // live update on every vote
  await load();
}

async function load() {
  $("list").innerHTML = "";
  const n = await contract.count();                    // read: free, no MetaMask popup
  for (let i = 0; i < n; i++) {
    const p = await contract.proposals(i);
    const li = document.createElement("li");
    li.textContent = `${p.name}: ${p.votes} votes `;
    const button = document.createElement("button");
    button.textContent = "Vote";
    button.onclick = () => vote(i);
    li.appendChild(button);
    $("list").appendChild(li);
  }
}

async function vote(i) {
  try {
    const tx = await contract.vote(i);                 // write: MetaMask pops up
    $("status").textContent = "Waiting for the block... " + tx.hash;
    await tx.wait();                                   // included in a block
    $("status").textContent = "Vote confirmed!";
    await load();
  } catch (err) {
    $("status").textContent = err.reason || err.shortMessage || err.message;
  }
}

$("connect").onclick = connect;
