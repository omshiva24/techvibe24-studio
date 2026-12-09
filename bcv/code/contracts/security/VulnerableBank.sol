// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

// DO NOT USE: shows the reentrancy bug behind the 2016 DAO hack
contract VulnerableBank {
    mapping(address => uint256) public balances;

    function deposit() external payable {
        balances[msg.sender] += msg.value;
    }

    function withdraw() external {
        uint256 amount = balances[msg.sender];
        require(amount > 0, "Nothing to withdraw");
        (bool ok, ) = payable(msg.sender).call{value: amount}("");   // sends BEFORE updating!
        require(ok, "Transfer failed");
        balances[msg.sender] = 0;                                     // too late
    }
}
