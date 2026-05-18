// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * @title VulnerableVault
 * @notice This contract contains intentional vulnerabilities for SmartAudit testing
 * @dev DO NOT use in production - this is for demonstration purposes only
 */
contract VulnerableVault {
    mapping(address => uint256) public balances;
    address public owner;
    bool public paused;

    // VULNERABILITY: No access control on constructor
    constructor() {
        owner = msg.sender;
    }

    function deposit() external payable {
        require(!paused, "Contract is paused");
        balances[msg.sender] += msg.value;
    }

    // VULNERABILITY: Reentrancy - sends ETH before updating balance
    function withdraw() external {
        uint256 balance = balances[msg.sender];
        require(balance > 0, "No balance");

        // VULNERABILITY: External call before state update
        (bool success, ) = msg.sender.call{value: balance}("");
        require(success, "Transfer failed");

        // State update AFTER external call - vulnerable to reentrancy
        balances[msg.sender] = 0;
    }

    // VULNERABILITY: tx.origin for authentication
    function setOwner(address newOwner) external {
        require(tx.origin == owner, "Not owner");
        owner = newOwner;
    }

    // VULNERABILITY: Unchecked return value
    function transfer(address to, uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient balance");
        balances[msg.sender] -= amount;
        balances[to] += amount;

        // VULNERABILITY: Not checking if transfer succeeded
        payable(to).transfer(amount);
    }

    // VULNERABILITY: Timestamp dependence
    function isLucky() external view returns (bool) {
        return block.timestamp % 2 == 0;
    }

    // VULNERABILITY: No event emissions
    function updateBalance(address user, uint256 amount) external {
        balances[user] = amount;
    }

    // VULNERABILITY: Denial of service with unbounded loop
    function batchWithdraw(address[] calldata users) external {
        for (uint256 i = 0; i < users.length; i++) {
            uint256 balance = balances[users[i]];
            if (balance > 0) {
                (bool success, ) = users[i].call{value: balance}("");
                if (success) {
                    balances[users[i]] = 0;
                }
            }
        }
    }

    // VULNERABILITY: Self-destruct can drain contract
    function destroy() external {
        require(msg.sender == owner, "Not owner");
        selfdestruct(payable(owner));
    }

    receive() external payable {
        balances[msg.sender] += msg.value;
    }
}
