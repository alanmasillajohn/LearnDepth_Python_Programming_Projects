"""
CUSTOMER SUPPORT TICKET MANAGEMENT

Command-line ticket register

Run:
    python Customer_Support_Ticket_Management.py

Data is stored in tickets.json in the same folder.

"""

import json
import os
from datetime import date

DATA_FILE = "Tickets.json"

VALID_PRIORITIES = ["High", "Medium", "Low"]
VALID_STATUSES = ["Open", "In Progress", "Pending", "Resolved"]
VALID_CATEGORIES = ["Billing", "Technical", "Account", "Delivery", "Product","Refund", "Service", "Other"]


def sample_tickets():

    """ Return 30 example tickets with varied categories, priorities, and statuses. """

    examples = [("C1001", "Aarav Sharma", "Technical", "Mobile app crashes on login", "High", "Open", "2026-12-01"),
                ("C1002", "Priya Nair", "Billing", "Charged twice for monthly plan", "High", "In Progress", "2026-12-01"),
                ("C1003", "Rohan Gupta", "Account", "Unable to reset account password", "Medium", "Open", "2026-12-02"),
                ("C1004", "Meera Iyer", "Delivery", "Order has not arrived", "High", "Pending", "2026-12-02"),
                ("C1005", "Kabir Das", "Product", "Product arrived with damaged packaging", "Low", "Resolved", "2026-12-02"),
                ("C1006", "Ananya Rao", "Refund", "Refund not reflected in bank account", "High", "In Progress", "2026-12-03"),
                ("C1007", "Vikram Singh", "Technical", "Website page loads very slowly", "Medium", "Open", "2026-12-03"),
                ("C1008", "Ishita Bose", "Service", "Request for plan upgrade assistance", "Low", "Resolved", "2026-12-03"),
                ("C1009", "Arjun Menon", "Billing", "Invoice contains incorrect tax amount", "Medium", "Pending", "2026-12-04"),
                ("C1010", "Diya Kapoor", "Account", "Account locked after several attempts", "High", "Open", "2026-12-04"),
                ("C1011", "Neel Joshi", "Delivery", "Tracking link shows no updates", "Low", "In Progress", "2026-12-05"),
                ("C1012", "Sara Khan", "Technical", "Cannot upload attachment to portal", "Medium", "Open", "2026-12-05"),
                ("C1013", "Aditya Pillai", "Product", "Feature request for dark mode", "Low", "Pending", "2026-12-05"),
                ("C1014", "Tara Reddy", "Refund", "Cancelled order refund is delayed", "High", "Resolved", "2026-12-06"),
                ("C1015", "Dev Malhotra", "Billing", "Subscription renewal failed", "Medium", "In Progress", "2026-12-06"),
                ("C1016", "Nisha Verma", "Service", "Customer requested callback", "Low", "Open", "2026-12-07"),
                ("C1017", "Yash Chawla", "Technical", "Desktop application will not launch", "High", "Pending", "2026-12-07"),
                ("C1018", "Pooja Shah", "Account", "Update registered phone number", "Low", "Resolved", "2026-12-07"),
                ("C1019", "Karan Bhat", "Delivery", "Received wrong item in parcel", "High", "Open", "2026-12-08"),
                ("C1020", "Lavanya S", "Billing", "Need clarification about service fee", "Low", "Resolved", "2026-12-08"),
                ("C1021", "Om Prakash", "Technical", "Two-factor authentication code not received", "High", "In Progress", "2026-12-09"),
                ("C1022", "Riya Thomas", "Product", "Product instructions are unclear", "Medium", "Open", "2026-12-09"),
                ("C1023", "Manav Jain", "Refund", "Partial refund amount is incorrect", "Medium", "Pending", "2026-12-09"),
                ("C1024", "Sana Ali", "Service", "Request to change appointment date", "Low", "Resolved", "2026-12-10"),
                ("C1025", "Harish Kumar", "Account", "Duplicate customer profile found", "Medium", "In Progress", "2026-12-10"),
                ("C1026", "Aditi Sen", "Technical", "Checkout page displays an error", "High", "Open", "2026-12-11"),
                ("C1027", "Rahul Dutta", "Delivery", "Delivery address needs correction", "Medium", "Pending", "2026-12-11"),
                ("C1028", "Maya Fernandes", "Billing", "Discount code was not applied", "Low", "Resolved", "2026-12-12"),
                ("C1029", "Siddharth Roy", "Technical", "Export report produces an empty file", "Medium", "Open", "2026-12-12"),
                ("C1030", "Zoya Mirza", "Other", "General feedback about support experience", "Low", "Resolved", "2026-12-13")]
    
    tickets = []

    for i, item in enumerate(examples, start = 1):

        customer_id, name, category, description, priority, status, received = item

        tickets.append({"ticket_id": f"T{i:04d}",
                        "customer_id": customer_id,
                        "customer_name": name,
                        "category": category,
                        "description": description,
                        "date_received": received,
                        "priority": priority,
                        "status": status,
                        "resolution_note": "Issue resolved and customer informed." if status == "Resolved" else ""})
    return tickets


def load_tickets():

    """ Load ticket data from JSON; create starter data on first run. """

    if not os.path.exists(DATA_FILE):

        tickets = sample_tickets()

        save_tickets(tickets)
        return tickets
    
    try:
        with open(DATA_FILE, "r", encoding = "utf-8") as file:
            return json.load(file)
        
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read data file. Loading sample tickets.")

        return sample_tickets()


def save_tickets(tickets):

    """ Save all tickets to JSON file. """
    with open(DATA_FILE, "w", encoding = "utf-8") as file:

        json.dump(tickets, file, indent = 4)


def get_ticket_by_id(tickets, ticket_id):

    for ticket in tickets:

        if ticket["ticket_id"].lower() == ticket_id.lower():
            return ticket
        
    return None


def show_ticket(ticket):

    print("\n" + "-" * 55)

    for key, value in ticket.items():
        print(f"{key.replace('_', ' ').title():<20}: {value}")

    print("-" * 55)


def list_tickets(tickets):

    if not tickets:

        print("No matching tickets found.")
        return
    
    print(f"\n{'Ticket ID':<10} {'Customer':<20} {'Priority':<8} {'Status':<13} {'Received'}")
    print("-" * 70)

    for ticket in tickets:

        print(f"{ticket['ticket_id']:<10} {ticket['customer_name'][:19]:<20} "
              f"{ticket['priority']:<8} {ticket['status']:<13} {ticket['date_received']}")


def create_ticket(tickets):

    print("\n--- Create New Ticket ---")

    existing_ids = [ticket["ticket_id"].lower() for ticket in tickets]

    ticket_id = input("Ticket ID (e.g. T1031): ").strip()

    if not ticket_id:

        print("Ticket ID cannot be blank.")
        return
    
    if ticket_id.lower() in existing_ids:

        print("Ticket ID must be unique. Ticket was not created.")
        return

    customer_id = input("Customer ID: ").strip()
    customer_name = input("Customer name: ").strip()
    category = input(f"Category {VALID_CATEGORIES}: ").strip().title()
    description = input("Issue description: ").strip()
    received = input(f"Date received (YYYY-MM-DD, blank for today {date.today()}): ").strip()

    if not received:
        received = date.today().isoformat()

    try:
        date.fromisoformat(received)

    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")

        return

    if not all([customer_id, customer_name, category, description]):
        print("Customer ID, name, category and description are required.")
        return
    
    if category not in VALID_CATEGORIES:
        print("Invalid category. Choose from:", ", ".join(VALID_CATEGORIES))
        return

    priority = input("Priority (High/Medium/Low): ").strip().title()

    if priority not in VALID_PRIORITIES:
        print("Invalid priority. Ticket was not created.")
        return

    status = input("Status (Open/In Progress/Pending/Resolved) [Open]: ").strip().title() or "Open"

    if status not in VALID_STATUSES:
        print("Invalid status. Ticket was not created.")
        return
    
    resolution_note = ""
    if status == "Resolved":

        resolution_note = input("Resolution note (required): ").strip()

        if not resolution_note:
            print("A resolved ticket must include a resolution note.")
            return

    tickets.append({"ticket_id": ticket_id,
                    "customer_id": customer_id,
                    "customer_name": customer_name,
                    "category": category,
                    "description": description,
                    "date_received": received,
                    "priority": priority,
                    "status": status,
                    "resolution_note": resolution_note})
    
    save_tickets(tickets)

    print("Ticket created successfully.")


def search_tickets(tickets):

    print("\nSearch by: 1 Ticket ID  2 Customer ID  3 Status  4 Priority")

    choice = input("Select search type: ").strip()
    search_value = input("Enter search value: ").strip()

    if choice == "1":
        results = [t for t in tickets if t["ticket_id"].lower() == search_value.lower()]

    elif choice == "2":
        results = [t for t in tickets if t["customer_id"].lower() == search_value.lower()]

    elif choice == "3":
        if search_value.title() not in VALID_STATUSES:
            print("Invalid status.")
            return
        
        results = [t for t in tickets if t["status"] == search_value.title()]

    elif choice == "4":

        if search_value.title() not in VALID_PRIORITIES:
            print("Invalid priority.")
            return
        results = [t for t in tickets if t["priority"] == search_value.title()]

    else:
        print("Invalid search option.")
        return
    
    list_tickets(results)

    if len(results) == 1:
        show_ticket(results[0])


def update_ticket_status(tickets):

    ticket_id = input("Enter ticket ID to update: ").strip()
    ticket = get_ticket_by_id(tickets, ticket_id)

    if not ticket:
        print("Ticket not found.")
        return
    
    show_ticket(ticket)

    new_status = input(f"New status {VALID_STATUSES}: ").strip().title()

    if new_status not in VALID_STATUSES:

        print("Invalid status. No update made.")
        return
    
    if ticket["status"] == "Resolved" and new_status != "Resolved":
        confirm = input("Reopen resolved ticket? (y/n): ").strip().lower()

        if confirm != "y":
            print("Update cancelled.")
            return
        
    note = ticket["resolution_note"]

    if new_status == "Resolved":
        note = input("Resolution note (required): ").strip()

        if not note:
            print("Resolution note is required. No update made.")
            return
        
    # Only status and resolution note are changed; original ticket details remain intact.

    ticket["status"] = new_status
    ticket["resolution_note"] = note

    save_tickets(tickets)
    print("Ticket status updated successfully.")


def operational_report(tickets):

    open_statuses = ["Open", "In Progress", "Pending"]
    unresolved = [t for t in tickets if t["status"] in open_statuses]
    resolved = [t for t in tickets if t["status"] == "Resolved"]

    print("\n--- Operational Report ---")

    print(f"Total tickets       : {len(tickets)}")
    print(f"Open tickets        : {sum(1 for t in tickets if t['status'] == 'Open')}")
    print(f"In Progress tickets : {sum(1 for t in tickets if t['status'] == 'In Progress')}")
    print(f"Pending tickets     : {sum(1 for t in tickets if t['status'] == 'Pending')}")
    print(f"Resolved tickets    : {len(resolved)}")
    print(f"Unresolved backlog  : {len(unresolved)}")

    print("\nPriority-wise unresolved backlog:")

    for priority in VALID_PRIORITIES:
        count = sum(1 for t in unresolved if t["priority"] == priority)
        print(f"  {priority:<8}: {count}")

    print("\nResolved-ticket summary:")

    print(f"  Resolved total: {len(resolved)}")

    if resolved:
        print("  Resolved ticket IDs:", ", ".join(t["ticket_id"] for t in resolved))

    print("\nDaily status report (tickets received per date):")

    dates = sorted(set(t["date_received"] for t in tickets))

    for received_date in dates:

        day_tickets = [t for t in tickets if t["date_received"] == received_date]
        counts = {status: sum(1 for t in day_tickets if t["status"] == status)
                  for status in VALID_STATUSES}
        
        print(f"  {received_date}: total={len(day_tickets)}, "
              f"Open={counts['Open']}, In Progress={counts['In Progress']}, "
              f"Pending={counts['Pending']}, Resolved={counts['Resolved']}")


def main():
    tickets = load_tickets()

    print("Customer Support Ticket Management System")
    print(f"Loaded {len(tickets)} tickets. Data file: {DATA_FILE}")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Create ticket")
        print("2. View ticket register")
        print("3. View ticket details")
        print("4. Search / filter tickets")
        print("5. Update ticket status")
        print("6. Operational reports")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            create_ticket(tickets)

        elif choice == "2":
            list_tickets(tickets)

        elif choice == "3":
            ticket_id = input("Enter ticket ID: ").strip()
            ticket = get_ticket_by_id(tickets, ticket_id)
            show_ticket(ticket) if ticket else print("Ticket not found.")

        elif choice == "4":
            search_tickets(tickets)

        elif choice == "5":
            update_ticket_status(tickets)

        elif choice == "6":
            operational_report(tickets)

        elif choice == "7":
            print("Exiting. Ticket data has been saved.")
            break
        
        else:
            print("Invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
