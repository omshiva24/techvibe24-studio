// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {Test} from "forge-std/Test.sol";
import {Voting} from "../contracts/Voting.sol";
import {SimpleStorage} from "../contracts/SimpleStorage.sol";

contract VotingTest is Test {
    Voting voting;

    function setUp() public {
        string[] memory names = new string[](3);
        names[0] = "Alice";
        names[1] = "Bob";
        names[2] = "Carol";
        voting = new Voting(names);
    }

    function testVoteAndWinner() public {
        vm.prank(address(1));
        voting.vote(1);
        vm.prank(address(2));
        voting.vote(1);
        vm.prank(address(3));
        voting.vote(0);
        (string memory name, uint256 votes) = voting.winner();
        assertEq(name, "Bob");
        assertEq(votes, 2);
        assertEq(voting.count(), 3);
    }

    function testNoDoubleVoting() public {
        vm.startPrank(address(1));
        voting.vote(0);
        vm.expectRevert(bytes("Already voted"));
        voting.vote(1);
        vm.stopPrank();
    }

    function testOnlyChairCanClose() public {
        vm.prank(address(9));
        vm.expectRevert(bytes("Only chairperson"));
        voting.close();
        voting.close();
        vm.prank(address(1));
        vm.expectRevert(bytes("Voting closed"));
        voting.vote(0);
    }

    function testSimpleStorage() public {
        SimpleStorage s = new SimpleStorage();
        s.set(42);
        assertEq(s.get(), 42);
        assertEq(s.owner(), address(this));
    }
}
