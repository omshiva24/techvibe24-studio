// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

contract SimpleStorage {
    uint256 private number;               // state variable: stored on the blockchain
    address public owner;                 // "public" creates a free getter

    event NumberChanged(address indexed by, uint256 newNumber);

    constructor() {
        owner = msg.sender;               // whoever deploys the contract
    }

    function set(uint256 newNumber) external {
        number = newNumber;               // costs gas: it changes state
        emit NumberChanged(msg.sender, newNumber);
    }

    function get() external view returns (uint256) {
        return number;                    // view: free to call, reads only
    }
}
