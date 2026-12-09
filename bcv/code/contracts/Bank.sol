// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

contract Bank {
    mapping(address => uint256) public balances;

    event Deposited(address indexed user, uint256 amount);
    event Withdrawn(address indexed user, uint256 amount);

    function deposit() external payable {
        require(msg.value > 0, "Send some ETH");
        balances[msg.sender] += msg.value;
        emit Deposited(msg.sender, msg.value);
    }

    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Not enough balance");   // 1. checks
        balances[msg.sender] -= amount;                                   // 2. effects
        (bool ok, ) = payable(msg.sender).call{value: amount}("");        // 3. interaction
        require(ok, "Transfer failed");
        emit Withdrawn(msg.sender, amount);
    }
}
