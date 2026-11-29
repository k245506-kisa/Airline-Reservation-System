# Airline-Reservation-System
Blockchain Technology Project
# Blockchain-Based Airline Ticketing System

# Project Overview

The Blockchain-Based Airline Ticketing System is a Python-based prototype that demonstrates how blockchain concepts and smart contract logic can improve the traditional airline ticket booking process.

The system simulates interactions between three main participants: the airline, travel agents, and passengers. It automates important ticketing operations, including flight creation, ticket booking, escrow payments, cancellations, refunds, ticket reselling, and airline-agent commission settlements.

The main objective is to demonstrate how predefined rules can be implemented programmatically to make airline ticketing more transparent, controlled, and reliable.

*Note:* This project is currently implemented as a Python simulation of the proposed blockchain system. It does not directly connect to Ethereum or deploy actual smart contracts.

# Objectives

- Simulate a blockchain-based airline ticket booking process.
- Prevent passengers from booking an already occupied seat.
- Demonstrate escrow-based payment management.
- Implement time-based ticket refund policies.
- Restrict ticket resale through predefined conditions.
- Calculate airline royalties from ticket resales.
- Automate commission calculations for registered travel agents.

# Key Features

# 1. Flight Creation
The airline can create flights by entering a flight ID, ticket price, departure time and number of available seats.

# 2. Travel Agent Registration
The airline can register travel agents and assign commission percentages.

# 3. Ticket Booking
Passengers can select flights and available seats. The system generates a unique booking reference and a simulated ticket ID.

# 4. Escrow Payment
The passenger's fare is stored in an escrow balance until cancellation or settlement conditions are applied.

# 5. Automatic Refund Calculation
The system follows the following refund policy:

| Cancellation Time | Refund Percentage |
|---|---:|
| More than 72 hours before departure | 100% |
| 24 to 72 hours before departure | 50% |
| Less than 24 hours before departure | 0% |
| Airline cancels the flight | 100% |

# 6. Controlled Ticket Resale
The system enforces four resale conditions:

- The resale price cannot exceed 110% of the original fare.
- Each ticket can only be resold once.
- Resale is restricted within 24 hours of departure.
- The airline receives a 5% royalty from the resale price.

# 7. Airline-Agent Settlement
After departure, the system calculates the commission earned by registered travel agents and transfers the remaining simulated fare balance to the airline.

# Technologies Used

- **Python:** Main programming language used to develop the prototype.
- **Visual Studio Code:** Development environment used to write and execute the program.
- **Dictionaries:** Used to store flights, agents, bookings and escrow balances.
- **Functions:** Used to organize different operations of the system.
- **Conditional Statements:** Used to enforce booking, refund and resale rules.

No external Python libraries are required.

# Main Menu

The system provides the following operations:

| Option | Operation |
|---|---|
| 1 | Create Flight |
| 2 | Register Travel Agent |
| 3 | View Available Flights |
| 4 | Book Ticket |
| 5 | Cancel Ticket and Calculate Refund |
| 6 | List Ticket for Resale |
| 7 | Buy Resale Ticket |
| 8 | Cancel Flight |
| 9 | Settle Airline and Agent Payments |
| 10 | View All Bookings |
| 0 | Exit |

## Blockchain Concepts Demonstrated

Although the current implementation uses Python, its business logic demonstrates several concepts associated with blockchain-based systems:

- **Smart Contracts:** Predefined rules are represented through Python functions and conditional statements.
- **Escrow:** Passenger payments are held until the appropriate settlement or refund process.
- **NFT Concept:** Each booking receives a unique simulated ticket identifier, representing the idea of a unique digital ticket.
- **Automation:** Refunds, resale restrictions and commission calculations are handled automatically.
- **Transparency:** The program allows users to view booking records and simulated payment balances.

## Limitations

This project is an educational prototype and has the following limitations:

- It does not connect to an actual Ethereum network.
- Solidity smart contracts are not deployed in this Python implementation.
- Ticket IDs are simulated and are not actual ERC-721 NFTs.
- Escrow payments are simulated and do not involve real cryptocurrency.
- Information is stored in Python dictionaries and is lost when the program closes.
- Blockchain consensus, transaction verification and gas fees are not implemented.

# Future Improvements

The project can be extended through:

- Developing and deploying Solidity smart contracts on Ethereum.
- Implementing actual ERC-721 ticket tokens.
- Integrating cryptocurrency wallets for payments.
- Connecting the system to a decentralized application (DApp).
- Implementing a database or decentralized storage solution.
- Adding a user-friendly graphical interface.

# Conclusion

The project demonstrates how airline ticketing operations can be automated through predefined rules inspired by blockchain and smart contract technology. It provides a practical Python simulation of booking, escrow, refund, resale and settlement processes.

The prototype serves as a foundation for a more advanced implementation using Solidity and the Ethereum blockchain.

**Project:** Blockchain-Based Airline Ticketing System  
**Programming Language:** Python  
**Development Environment:** Visual Studio Code
