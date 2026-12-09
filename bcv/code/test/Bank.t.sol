// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {Test} from "forge-std/Test.sol";
import {Bank} from "../contracts/Bank.sol";
import {VulnerableBank} from "../contracts/security/VulnerableBank.sol";
import {Attacker} from "../contracts/security/Attacker.sol";

contract BankAttacker {
    Bank public bank;
    uint256 public amount;

    constructor(Bank b) {
        bank = b;
    }

    function attack() external payable {
        amount = msg.value;
        bank.deposit{value: msg.value}();
        bank.withdraw(amount);
    }

    receive() external payable {
        if (address(bank).balance >= amount) bank.withdraw(amount);
    }
}

contract BankTest is Test {
    Bank bank;
    address alice = makeAddr("alice");

    function setUp() public {
        bank = new Bank();
        vm.deal(alice, 10 ether);
    }

    function testDepositAndWithdraw() public {
        vm.prank(alice);
        bank.deposit{value: 3 ether}();
        assertEq(bank.balances(alice), 3 ether);
        vm.prank(alice);
        bank.withdraw(1 ether);
        assertEq(bank.balances(alice), 2 ether);
        assertEq(alice.balance, 8 ether);
    }

    function testCannotOverdraw() public {
        vm.prank(alice);
        bank.deposit{value: 1 ether}();
        vm.prank(alice);
        vm.expectRevert(bytes("Not enough balance"));
        bank.withdraw(2 ether);
    }

    function testZeroDepositReverts() public {
        vm.expectRevert(bytes("Send some ETH"));
        bank.deposit{value: 0}();
    }
}

contract ReentrancyTest is Test {
    function testVulnerableBankIsDrained() public {
        VulnerableBank vb = new VulnerableBank();
        address victim = makeAddr("victim");
        vm.deal(victim, 10 ether);
        vm.prank(victim);
        vb.deposit{value: 10 ether}();
        Attacker attacker = new Attacker(address(vb));
        attacker.attack{value: 1 ether}();
        assertEq(address(vb).balance, 0);                 // the bank is empty
        assertEq(address(attacker).balance, 11 ether);    // 10 ETH stolen + 1 ETH own
    }

    function testSafeBankStopsTheAttack() public {
        Bank bank = new Bank();
        address victim = makeAddr("victim");
        vm.deal(victim, 10 ether);
        vm.prank(victim);
        bank.deposit{value: 10 ether}();
        BankAttacker attacker = new BankAttacker(bank);
        vm.expectRevert(bytes("Transfer failed"));
        attacker.attack{value: 1 ether}();
        assertEq(address(bank).balance, 10 ether);        // victim's money is safe
    }
}
