// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

contract Voting {
    struct Proposal {
        string name;
        uint256 votes;
    }

    Proposal[] public proposals;
    mapping(address => bool) public hasVoted;
    address public immutable chairperson;
    bool public open = true;

    event Voted(address indexed voter, uint256 indexed proposal);

    modifier onlyChair() {
        require(msg.sender == chairperson, "Only chairperson");
        _;
    }

    constructor(string[] memory names) {
        chairperson = msg.sender;
        for (uint256 i = 0; i < names.length; i++) {
            proposals.push(Proposal(names[i], 0));
        }
    }

    function vote(uint256 proposal) external {
        require(open, "Voting closed");
        require(!hasVoted[msg.sender], "Already voted");
        require(proposal < proposals.length, "No such proposal");
        hasVoted[msg.sender] = true;
        proposals[proposal].votes += 1;
        emit Voted(msg.sender, proposal);
    }

    function close() external onlyChair {
        open = false;
    }

    function count() external view returns (uint256) {
        return proposals.length;
    }

    function winner() external view returns (string memory name, uint256 votes) {
        uint256 best = 0;
        for (uint256 i = 1; i < proposals.length; i++) {
            if (proposals[i].votes > proposals[best].votes) best = i;
        }
        return (proposals[best].name, proposals[best].votes);
    }
}
