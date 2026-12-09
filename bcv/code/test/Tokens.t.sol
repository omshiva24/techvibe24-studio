// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {Test} from "forge-std/Test.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";
import {TechVibeToken} from "../contracts/TechVibeToken.sol";
import {StudentCertificate} from "../contracts/StudentCertificate.sol";

contract TokensTest is Test {
    TechVibeToken token;
    StudentCertificate cert;
    address alice = makeAddr("alice");
    address bob = makeAddr("bob");

    function setUp() public {
        token = new TechVibeToken();
        cert = new StudentCertificate();
    }

    function testSupplyAndTransfer() public {
        assertEq(token.decimals(), 18);
        assertEq(token.totalSupply(), 1_000_000 * 1e18);
        token.transfer(alice, 100 * 1e18);
        assertEq(token.balanceOf(alice), 100 * 1e18);
    }

    function testApproveAndTransferFrom() public {
        token.approve(alice, 50 * 1e18);
        vm.prank(alice);
        token.transferFrom(address(this), bob, 30 * 1e18);
        assertEq(token.balanceOf(bob), 30 * 1e18);
        assertEq(token.allowance(address(this), alice), 20 * 1e18);
    }

    function testOnlyOwnerMints() public {
        vm.prank(alice);
        vm.expectRevert(abi.encodeWithSelector(Ownable.OwnableUnauthorizedAccount.selector, alice));
        token.mint(alice, 1);
    }

    function testIssueCertificate() public {
        uint256 id = cert.issue(alice, "ipfs://QmExampleCertificate");
        assertEq(id, 1);
        assertEq(cert.ownerOf(1), alice);
        assertEq(cert.tokenURI(1), "ipfs://QmExampleCertificate");
    }

    function testCertificateIsSoulbound() public {
        cert.issue(alice, "ipfs://QmExampleCertificate");
        vm.prank(alice);
        vm.expectRevert(bytes("Soulbound: cannot transfer"));
        cert.transferFrom(alice, bob, 1);
    }
}
