# Railway Reservation System

import random

# Initial seat setup (example: 10 seats)
total_seats = 10
available_seats = list(range(1, total_seats + 1))

# Store bookings
bookings = {}

def check_availability():
    print("\nAvailable Seats:", available_seats)

def book_ticket():
    name = input("Enter your name: ")

    if not available_seats:
        print("No seats available!")
        return

    print("Available Seats:", available_seats)
    seat = int(input("Choose seat number: "))

    if seat in available_seats:
        ticket_id = random.randint(1000, 9999)
        bookings[ticket_id] = {"name": name, "seat": seat}
        available_seats.remove(seat)

        print(f"Ticket booked successfully!")
        print(f"Ticket ID: {ticket_id}")
    else:
        print("Seat not available!")

def view_ticket():
    ticket_id = int(input("Enter Ticket ID: "))

    if ticket_id in bookings:
        print("\nTicket Details:")
        print("Name:", bookings[ticket_id]["name"])
        print("Seat:", bookings[ticket_id]["seat"])
    else:
        print("Invalid Ticket ID!")

def cancel_ticket():
    ticket_id = int(input("Enter Ticket ID to cancel: "))

    if ticket_id in bookings:
        seat = bookings[ticket_id]["seat"]
        available_seats.append(seat)
        available_seats.sort()

        del bookings[ticket_id]
        print("Ticket cancelled successfully!")
    else:
        print("Invalid Ticket ID!")

def menu():
    while True:
        print("\n--- Railway Reservation System ---")
        print("1. Check Availability")
        print("2. Book Ticket")
        print("3. View Ticket")
        print("4. Cancel Ticket")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            check_availability()
        elif choice == '2':
            book_ticket()
        elif choice == '3':
            view_ticket()
        elif choice == '4':
            cancel_ticket()
        elif choice == '5':
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

# Run program
menu()