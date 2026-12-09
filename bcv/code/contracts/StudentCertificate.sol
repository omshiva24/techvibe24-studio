// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import {ERC721} from "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import {ERC721URIStorage} from "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";

contract StudentCertificate is ERC721URIStorage, Ownable {
    uint256 public nextId = 1;

    constructor() ERC721("TechVibe Certificate", "TVC") Ownable(msg.sender) {}

    function issue(address student, string calldata uri) external onlyOwner returns (uint256 id) {
        id = nextId++;
        _safeMint(student, id);           // creates NFT number id for the student
        _setTokenURI(id, uri);            // link to the JSON metadata (e.g. on IPFS)
    }

    // Soulbound: a certificate can be issued, but never transferred or sold
    function _update(address to, uint256 id, address auth) internal override returns (address from) {
        from = super._update(to, id, auth);
        require(from == address(0) || to == address(0), "Soulbound: cannot transfer");
    }
}
