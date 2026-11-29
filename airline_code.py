#k245506 and k245610

flights = {}
agents = {}
bookings = {}
escrow = {}

next_booking_number = 1
airline_balance = 0.0
airline_royalties = 0.0


# AIRLINE FUNCTIONS

def create_flight():
    """Only the airline role should create flights."""
    flight_id = input("Enter flight ID: ").strip().upper()

    if flight_id in flights:
        print("This flight already exists.")
        return

    try:
        hours_left = float(input("Hours remaining until departure: "))
        price = float(input("Ticket price in ETH: "))
        number_of_seats = int(input("Number of seats: "))

        if hours_left <= 0 or price <= 0 or number_of_seats <= 0:
            print("Values must be greater than zero.")
            return

        seats = {}
        for number in range(1, number_of_seats + 1):
            seat_id = "S" + str(number)
            seats[seat_id] = None

        flights[flight_id] = {
            "hours_left": hours_left,
            "price": price,
            "seats": seats,
            "cancelled": False
        }

        print("Flight created successfully.")

    except ValueError:
        print("Please enter valid numbers.")


def register_agent():
    """Register a travel agent and store the agent commission rate."""
    agent_name = input("Enter travel agent name: ").strip()

    if not agent_name:
        print("Agent name cannot be empty.")
        return

    if agent_name in agents:
        print("This agent is already registered.")
        return

    try:
        commission_rate = float(input("Enter commission percentage (e.g. 7): "))

        if commission_rate < 0 or commission_rate > 100:
            print("Commission must be between 0 and 100.")
            return

        agents[agent_name] = commission_rate / 100
        print("Agent registered successfully.")

    except ValueError:
        print("Please enter a valid commission percentage.")


def cancel_flight_by_airline():
    """The airline reports a flight cancellation."""
    flight_id = input("Enter flight ID to cancel: ").strip().upper()

    if flight_id not in flights:
        print("Flight not found.")
        return

    flight = flights[flight_id]
    if flight["cancelled"]:
        print("This flight is already cancelled.")
        return

    flight["cancelled"] = True

    for booking_id, booking in bookings.items():
        if booking["flight_id"] == flight_id and booking["status"] == "BOOKED":
            refund = booking["fare"]  # 100% refund, as shown in the report's results table.
            escrow[booking_id] -= refund
            booking["status"] = "CANCELLED"
            booking["refund_paid"] = refund
            flight["seats"][booking["seat_id"]] = None
            print(f"{booking_id}: 100% refund of {refund:.4f} ETH processed.")

    print("Flight cancellation processed.")


# PASSENGER / BOOKING FUNCTIONS 

def show_flights():
    if not flights:
        print("No flights are available.")
        return

    print("\nAVAILABLE FLIGHTS")
    for flight_id, flight in flights.items():
        available_seats = [
            seat for seat, booking_id in flight["seats"].items()
            if booking_id is None
        ]
        status = "CANCELLED" if flight["cancelled"] else "ACTIVE"
        print(
            f"{flight_id} | Price: {flight['price']:.4f} ETH | "
            f"Hours left: {flight['hours_left']} | "
            f"Available seats: {', '.join(available_seats) or 'None'} | {status}"
        )


def book_ticket():
    global next_booking_number

    passenger = input("Enter passenger name: ").strip()
    flight_id = input("Enter flight ID: ").strip().upper()

    if flight_id not in flights:
        print("Flight not found.")
        return

    flight = flights[flight_id]

    if flight["cancelled"]:
        print("This flight has been cancelled.")
        return

    if flight["hours_left"] <= 0:
        print("This flight has already departed.")
        return

    seat_id = input("Enter seat ID (e.g. S1): ").strip().upper()

    if seat_id not in flight["seats"]:
        print("Invalid seat.")
        return

    if flight["seats"][seat_id] is not None:
        print("This seat is already booked.")
        return

    agent_name = input("Travel agent name, or press Enter for direct booking: ").strip()

    if agent_name and agent_name not in agents:
        print("This travel agent is not registered.")
        return

    booking_id = "B" + str(next_booking_number)
    next_booking_number += 1

    fare = flight["price"]

    bookings[booking_id] = {
        "passenger": passenger,
        "flight_id": flight_id,
        "seat_id": seat_id,
        "fare": fare,
        "agent": agent_name if agent_name else None,
        "status": "BOOKED",
        "refund_paid": 0.0,
        "resale_count": 0,
        "owner": passenger,
        "resale_price": None
    }

    # The fare is held in escrow instead of being immediately paid to the airline.
    escrow[booking_id] = fare

    # This represents a unique ticket ID. It is NOT a real ERC-721 token.
    flight["seats"][seat_id] = booking_id

    print("\nBOOKING SUCCESSFUL")
    print(f"Booking reference: {booking_id}")
    print(f"Passenger: {passenger}")
    print(f"Seat: {seat_id}")
    print(f"Fare locked in escrow: {fare:.4f} ETH")
    print(f"Unique simulated ticket ID: TICKET-{booking_id}")


def cancel_ticket():
    booking_id = input("Enter booking reference: ").strip().upper()

    if booking_id not in bookings:
        print("Booking not found.")
        return

    booking = bookings[booking_id]

    if booking["status"] != "BOOKED":
        print("This ticket cannot be cancelled.")
        return

    flight = flights[booking["flight_id"]]

    try:
        hours_left = float(input("Hours remaining until departure: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    # Apply the time-based refund policy 
    if hours_left > 72:
        refund_percentage = 1.00
    elif hours_left >= 24:
        refund_percentage = 0.50
    else:
        refund_percentage = 0.00

    refund_amount = booking["fare"] * refund_percentage

    if refund_amount > escrow[booking_id]:
        print("Refund cannot be processed because escrow funds are insufficient.")
        return

    escrow[booking_id] -= refund_amount
    booking["refund_paid"] = refund_amount
    booking["status"] = "CANCELLED"
    flight["seats"][booking["seat_id"]] = None

    print("\nCANCELLATION SUCCESSFUL")
    print(f"Refund rate: {refund_percentage * 100:.0f}%")
    print(f"Refund amount: {refund_amount:.4f} ETH")
    print("Seat has been released.")


#  RESALE FUNCTIONS 

def list_ticket_for_resale():
    booking_id = input("Enter booking reference: ").strip().upper()

    if booking_id not in bookings:
        print("Booking not found.")
        return

    booking = bookings[booking_id]
    flight = flights[booking["flight_id"]]

    if booking["status"] != "BOOKED":
        print("Only active tickets can be resold.")
        return

    if booking["resale_count"] >= 1:
        print("This ticket has already been resold once.")
        return

    if flight["hours_left"] <= 24:
        print("Resale is locked within 24 hours of departure.")
        return

    try:
        resale_price = float(input("Enter resale price in ETH: "))
    except ValueError:
        print("Please enter a valid price.")
        return

    maximum_price = booking["fare"] * 1.10

    if resale_price <= 0:
        print("Resale price must be greater than zero.")
        return

    if resale_price > maximum_price:
        print(f"Resale rejected. Maximum allowed price is {maximum_price:.4f} ETH.")
        return

    booking["resale_price"] = resale_price
    print("Ticket listed for resale successfully.")
    print(f"Maximum permitted resale price: {maximum_price:.4f} ETH")


def buy_resale_ticket():
    booking_id = input("Enter booking reference: ").strip().upper()

    if booking_id not in bookings:
        print("Booking not found.")
        return

    booking = bookings[booking_id]
    flight = flights[booking["flight_id"]]

    if booking["status"] != "BOOKED" or booking["resale_price"] is None:
        print("This ticket is not available for resale.")
        return

    if flight["hours_left"] <= 24:
        print("Resale is locked within 24 hours of departure.")
        return

    if booking["resale_count"] >= 1:
        print("Only one resale is allowed.")
        return

    new_owner = input("Enter buyer's name: ").strip()
    if not new_owner:
        print("Buyer name cannot be empty.")
        return

    resale_price = booking["resale_price"]
    royalty = resale_price * 0.05
    seller_receives = resale_price - royalty

    # Simulate payment distribution and transfer of ticket ownership.
    booking["owner"] = new_owner
    booking["resale_count"] += 1
    booking["resale_price"] = None

    global airline_royalties
    airline_royalties += royalty

    print("\nRESALE SUCCESSFUL")
    print(f"New ticket owner: {new_owner}")
    print(f"Seller receives: {seller_receives:.4f} ETH")
    print(f"Airline receives 5% royalty: {royalty:.4f} ETH")
    print("Ticket ownership has been transferred in the simulation.")


#  AIRLINE-AGENT SETTLEMENT

def settle_flights():
    global airline_balance

    try:
        flight_id = input("Enter departed flight ID for settlement: ").strip().upper()
        if flight_id not in flights:
            print("Flight not found.")
            return

        hours_left = float(input("Enter hours remaining (use 0 if flight has departed): "))
    except ValueError:
        print("Please enter valid information.")
        return

    if hours_left > 0:
        print("Settlement is allowed only after departure.")
        return

    total_fares = 0.0
    total_commissions = 0.0

    for booking_id, booking in bookings.items():
        if booking["flight_id"] != flight_id:
            continue

        if booking["status"] == "SETTLED":
            continue

        amount_in_escrow = escrow[booking_id]
        commission = 0.0

        if booking["agent"] is not None:
            rate = agents[booking["agent"]]
            commission = amount_in_escrow * rate

        airline_share = amount_in_escrow - commission

        total_fares += amount_in_escrow
        total_commissions += commission
        airline_balance += airline_share

        print(
            f"{booking_id}: Agent commission = {commission:.4f} ETH, "
            f"Airline receives = {airline_share:.4f} ETH"
        )

        escrow[booking_id] = 0.0
        booking["status"] = "SETTLED"

    print("\nSETTLEMENT SUMMARY")
    print(f"Total funds settled: {total_fares:.4f} ETH")
    print(f"Total agent commissions: {total_commissions:.4f} ETH")
    print(f"Airline share from this settlement: {total_fares - total_commissions:.4f} ETH")
    print(f"Airline balance in simulation: {airline_balance:.4f} ETH")
    print(f"Resale royalties collected: {airline_royalties:.4f} ETH")


# DISPLAY FUNCTIONS

def view_bookings():
    if not bookings:
        print("No bookings have been made.")
        return

    print("\nTICKET RECORDS")
    for booking_id, booking in bookings.items():
        print(
            f"{booking_id} | Passenger: {booking['passenger']} | "
            f"Owner: {booking['owner']} | Flight: {booking['flight_id']} | "
            f"Seat: {booking['seat_id']} | Fare: {booking['fare']:.4f} ETH | "
            f"Status: {booking['status']} | Escrow: {escrow[booking_id]:.4f} ETH"
        )


def show_menu():
    print("\n========== BLOCKCHAIN AIRLINE TICKETING SYSTEM ==========")
    print("1. Create flight (Airline)")
    print("2. Register travel agent (Airline)")
    print("3. View available flights")
    print("4. Book ticket (Passenger)")
    print("5. Cancel ticket and calculate refund")
    print("6. List ticket for resale")
    print("7. Buy resale ticket")
    print("8. Cancel flight (Airline)")
    print("9. Settle airline and agent payments")
    print("10. View all bookings")
    print("0. Exit")


# MAIN PROGRAM 

def main():
    print("Welcome to the Blockchain-Based Airline Ticketing System!")
    print("This is a Python simulation of the rules described in the project report.")

    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            create_flight()
        elif choice == "2":
            register_agent()
        elif choice == "3":
            show_flights()
        elif choice == "4":
            book_ticket()
        elif choice == "5":
            cancel_ticket()
        elif choice == "6":
            list_ticket_for_resale()
        elif choice == "7":
            buy_resale_ticket()
        elif choice == "8":
            cancel_flight_by_airline()
        elif choice == "9":
            settle_flights()
        elif choice == "10":
            view_bookings()
        elif choice == "0":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid option. Please select a number from 0 to 10.")


if __name__ == "__main__":
    main()

