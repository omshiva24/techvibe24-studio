// The functions of Voting.sol that the web page uses (human-readable ABI)
export const ABI = [
  "function count() view returns (uint256)",
  "function proposals(uint256) view returns (string name, uint256 votes)",
  "function hasVoted(address) view returns (bool)",
  "function vote(uint256 proposal)",
  "event Voted(address indexed voter, uint256 indexed proposal)",
];
