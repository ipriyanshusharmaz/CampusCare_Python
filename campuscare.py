"""CampusCare - a beginner-friendly campus complaint management system.

Run:    python campus_complaint_system.py
Admin:  use the demonstration PIN ADMIN123 (change it before a demo if needed).
Data:   complaints.json is created beside this script, unless the
        CAMPUSCARE_DATA_FILE environment variable points somewhere else.

"""

from __future__ import annotations

import json
import os
import random
from datetime import datetime
from pathlib import Path
from typing import Any


# Ordered tuples are convenient for displaying menu options.
CATEGORIES = (
    "Wi-Fi / Internet",
    "Air Conditioning (AC)",
    "Projector / Classroom Equipment",
    "Cleanliness",
    "Water Cooler",
    "Hostel",
    "Laundry",
    "Other",
)

URGENCY_LEVELS = ("Emergency", "Urgent", "Normal", "Minor")
VALID_STATUSES = {"Reported", "In Progress", "Resolved"}  # A set supports fast membership checks.
PENDING_STATUSES = VALID_STATUSES - {"Resolved"}
PRIORITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}
ADMIN_CODE = "ADMIN123"  # Demonstration-only PIN; not secure authentication.
DEFAULT_DATA_FILE = Path(__file__).with_name("complaints.json")
DATA_FILE = Path(os.environ.get("CAMPUSCARE_DATA_FILE", str(DEFAULT_DATA_FILE)))


def load_complaints(file_path: Path = DATA_FILE) -> list[dict[str, Any]]:
    """Read saved complaints from JSON. Return an empty list on first run."""
    if not file_path.exists():
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            records = json.load(file)
        if not isinstance(records, list):
            raise ValueError("The saved data must be a JSON list.")
        return records
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Warning: Could not read saved complaints ({error}). Starting with an empty list.")
        return []


def save_complaints(complaints: list[dict[str, Any]], file_path: Path = DATA_FILE) -> bool:
    """Save complaint records in readable JSON format; return success/failure."""
    try:
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(complaints, file, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Error: Could not save complaints ({error}).")
        return False


def calculate_priority(urgency: str) -> str:
    """Convert the student's selected urgency into High, Medium, or Low."""
    urgency_to_priority = {
        "Emergency": "High",
        "Urgent": "High",
        "Normal": "Medium",
        "Minor": "Low",
    }
    return urgency_to_priority.get(urgency.strip().title(), "Medium")


def generate_complaint_id(existing_ids: set[str] | None = None) -> str:
    """Create an ID such as CMP-261125182200-472 and avoid duplicates."""
    if existing_ids is None:
        existing_ids = set()

    while True:
        timestamp = datetime.now().strftime("%y%m%d%H%M%S")
        random_part = random.randint(100, 999)
        complaint_id = f"CMP-{timestamp}-{random_part}"
        if complaint_id not in existing_ids:
            return complaint_id


def read_non_empty(prompt: str) -> str:
    """Keep asking until the user enters text that is not blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def choose_from_list(prompt: str, options: tuple[str, ...]) -> str:
    """Display numbered options and return the selected option."""
    while True:
        print(f"\n{prompt}")
        for number, option in enumerate(options, start=1):
            print(f"  {number}. {option}")
        choice = input("Enter the option number: ").strip()
        try:
            index = int(choice) - 1
            if 0 <= index < len(options):
                return options[index]
            print(f"Please enter a number from 1 to {len(options)}.")
        except ValueError:
            print("Please enter a valid whole number.")


def find_complaint(
    complaints: list[dict[str, Any]], complaint_id: str, enrollment_no: str | None = None
) -> dict[str, Any] | None:
    """Find a complaint by ID, optionally checking the student's enrollment number."""
    for complaint in complaints:
        same_id = complaint.get("complaint_id", "").casefold() == complaint_id.strip().casefold()
        same_student = (
            enrollment_no is None
            or complaint.get("enrollment_no", "").casefold() == enrollment_no.strip().casefold()
        )
        if same_id and same_student:
            return complaint
    return None


def get_summary(complaints: list[dict[str, Any]]) -> dict[str, Any]:
    """Calculate total, pending, resolved, priority, and category counts."""
    total = len(complaints)
    resolved = sum(1 for item in complaints if item.get("status") == "Resolved")
    pending = sum(1 for item in complaints if item.get("status") in PENDING_STATUSES)

    priority_counts = {"High": 0, "Medium": 0, "Low": 0}
    category_counts: dict[str, int] = {}
    for item in complaints:
        priority = item.get("priority", "Medium")
        priority_counts[priority] = priority_counts.get(priority, 0) + 1
        category = item.get("category", "Unknown")
        category_counts[category] = category_counts.get(category, 0) + 1

    return {
        "total": total,
        "pending": pending,
        "resolved": resolved,
        "priority_counts": priority_counts,
        "category_counts": category_counts,
    }


def submit_complaint(complaints: list[dict[str, Any]]) -> None:
    """Collect student and issue details, assign priority, and save a record."""
    print("\n--- Register a Campus Complaint ---")
    student_name = read_non_empty("Student name: ")
    enrollment_no = read_non_empty("Enrollment number: ")
    category = choose_from_list("Select the problem category", CATEGORIES)
    location = read_non_empty("Exact campus location (building / floor / room): ")
    description = read_non_empty("Describe the problem: ")
    urgency = choose_from_list("Select how urgent the problem is", URGENCY_LEVELS)

    priority = calculate_priority(urgency)
    existing_ids = {item.get("complaint_id", "") for item in complaints}
    now = datetime.now().isoformat(timespec="seconds")
    complaint = {
        "complaint_id": generate_complaint_id(existing_ids),
        "student_name": student_name,
        "enrollment_no": enrollment_no,
        "category": category,
        "location": location,
        "description": description,
        "urgency": urgency,
        "priority": priority,
        "status": "Reported",
        "submitted_at": now,
        "updated_at": now,
        "resolution_note": "",
    }

    complaints.append(complaint)
    if save_complaints(complaints):
        print("\nComplaint submitted successfully.")
        print(f"Your complaint ID is: {complaint['complaint_id']}")
        print(f"Priority assigned: {priority}")
        print("Save the complaint ID to track this complaint later.")
    else:
        complaints.pop()  # Do not pretend the record was saved if writing failed.
        print("The complaint was not stored. Please try again later.")


def track_complaint(complaints: list[dict[str, Any]]) -> None:
    """Let a student check status using complaint ID and enrollment number."""
    print("\n--- Track a Complaint ---")
    complaint_id = read_non_empty("Complaint ID: ")
    enrollment_no = read_non_empty("Enrollment number: ")
    complaint = find_complaint(complaints, complaint_id, enrollment_no)

    if complaint is None:
        print("No matching complaint found. Check the ID and enrollment number.")
        return

    print("\nComplaint found")
    print(f"ID:          {complaint['complaint_id']}")
    print(f"Category:    {complaint['category']}")
    print(f"Location:    {complaint['location']}")
    print(f"Priority:    {complaint['priority']}")
    print(f"Status:      {complaint['status']}")
    print(f"Submitted:   {complaint['submitted_at']}")
    print(f"Last update: {complaint['updated_at']}")
    if complaint.get("resolution_note"):
        print(f"Admin note:  {complaint['resolution_note']}")


def print_complaint(complaint: dict[str, Any]) -> None:
    """Print one complaint in a readable format."""
    print("-" * 65)
    print(f"ID: {complaint.get('complaint_id', 'N/A')} | Priority: {complaint.get('priority', 'N/A')} | Status: {complaint.get('status', 'N/A')}")
    print(f"Student: {complaint.get('student_name', 'N/A')} ({complaint.get('enrollment_no', 'N/A')})")
    print(f"Category: {complaint.get('category', 'N/A')} | Location: {complaint.get('location', 'N/A')}")
    print(f"Description: {complaint.get('description', 'N/A')}")
    print(f"Urgency: {complaint.get('urgency', 'N/A')} | Submitted: {complaint.get('submitted_at', 'N/A')}")
    if complaint.get("resolution_note"):
        print(f"Admin note: {complaint['resolution_note']}")


def view_all_complaints(complaints: list[dict[str, Any]]) -> None:
    """Display every complaint with High priority first."""
    if not complaints:
        print("\nThere are no complaints in the system yet.")
        return

    ordered = sorted(
        complaints,
        key=lambda item: (PRIORITY_ORDER.get(item.get("priority", "Medium"), 1), item.get("submitted_at", "")),
    )
    print(f"\n--- All Complaints ({len(ordered)}) ---")
    for complaint in ordered:
        print_complaint(complaint)
    print("-" * 65)


def update_complaint_status(complaints: list[dict[str, Any]]) -> None:
    """Allow an administrator to update a complaint's status and add a note."""
    print("\n--- Update Complaint Status ---")
    complaint_id = read_non_empty("Complaint ID to update: ")
    complaint = find_complaint(complaints, complaint_id)
    if complaint is None:
        print("Complaint ID not found.")
        return

    print(f"Current status: {complaint['status']}")
    new_status = choose_from_list("Select the new status", ("Reported", "In Progress", "Resolved"))
    note = input("Admin note (optional; press Enter to skip): ").strip()

    complaint["status"] = new_status
    complaint["updated_at"] = datetime.now().isoformat(timespec="seconds")
    if note:
        complaint["resolution_note"] = note

    if save_complaints(complaints):
        print(f"Complaint {complaint_id} updated to: {new_status}")
    else:
        print("The update could not be saved. Check the data file permissions.")


def show_summary(complaints: list[dict[str, Any]]) -> None:
    """Display totals and the most frequently reported categories."""
    summary = get_summary(complaints)
    print("\n--- Complaint Summary ---")
    print(f"Total complaints:    {summary['total']}")
    print(f"Pending complaints:  {summary['pending']}")
    print(f"Resolved complaints: {summary['resolved']}")
    print("\nPriority totals:")
    for priority in ("High", "Medium", "Low"):
        print(f"  {priority}: {summary['priority_counts'].get(priority, 0)}")

    print("\nComplaints by category:")
    if summary["category_counts"]:
        for category, count in sorted(summary["category_counts"].items(), key=lambda pair: (-pair[1], pair[0])):
            print(f"  {category}: {count}")
    else:
        print("  No complaints recorded yet.")


def admin_menu(complaints: list[dict[str, Any]]) -> None:
    """Show administrator actions after checking the demonstration PIN."""
    print("\n--- Administrator Login ---")
    code = input("Enter the demonstration admin PIN: ").strip()
    if code != ADMIN_CODE:
        print("Incorrect PIN. Returning to the main menu.")
        return

    while True:
        print("\n=== Admin Menu ===")
        print("1. View all complaints (High priority first)")
        print("2. Update complaint status")
        print("3. View complaint summary")
        print("4. Log out")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_all_complaints(complaints)
        elif choice == "2":
            update_complaint_status(complaints)
        elif choice == "3":
            show_summary(complaints)
        elif choice == "4":
            print("Logged out of administrator mode.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 4.")


def main() -> None:
    """Run the main application menu until the user chooses Exit."""
    complaints = load_complaints()
    print("=" * 55)
    print("        CAMPUSCARE - CAMPUS COMPLAINT SYSTEM")
    print("=" * 55)

    while True:
        print("\n=== Main Menu ===")
        print("1. Register a complaint (Student)")
        print("2. Track a complaint (Student)")
        print("3. Administrator panel")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            submit_complaint(complaints)
        elif choice == "2":
            track_complaint(complaints)
        elif choice == "3":
            admin_menu(complaints)
        elif choice == "4":
            print("Thank you for using CampusCare. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped safely. Goodbye!")
