# CampusCare_PythonProject
# 🏫 CampusCare – Campus Complaint Management System

A Python-based Campus Complaint Management System developed as a mini project for **Computational Thinking and Programming (2026CSAE100)** at Bennett University.

CampusCare provides a simple way for students to register campus-related complaints, track their status, and helps administrators manage and prioritize reported issues.

---

## 📌 About the Project

Students often face problems on campus, such as Wi-Fi interruptions, faulty air conditioning, broken classroom equipment, cleanliness issues, and hostel maintenance problems.

CampusCare aims to organize this process through a centralized complaint management system built using Python.

The system allows students to submit complaints, receive unique complaint IDs, track progress, and check whether their issues have been resolved.

## ✨ Key Features

- 📝 **Complaint Registration:** Register complaints with student details, category, location, and description.
- 🆔 **Unique Complaint ID:** Automatically generates a unique ID for every complaint.
- 📊 **Priority Management:** Assigns High, Medium, or Low priority based on urgency.
- 🔍 **Complaint Tracking:** Track complaints using complaint ID and enrollment number.
- 🔐 **Admin Panel:** Allows administrators to view complaints and update their status.
- 📁 **JSON Data Storage:** Stores complaint records locally using JSON.
- 📈 **Complaint Summary:** Displays total, pending, resolved, priority-wise, and category-wise complaint statistics.
- ⚠️ **Input Validation:** Handles invalid inputs and prevents empty required fields.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| JSON | Data storage |
| Random | Unique ID generation |
| Datetime | Date and time tracking |
| Pathlib & OS | File management |

## 📂 Project Structure

```text
CampusCare_PythonProject/
│
├── campuscare.py
├── README.md
└── complaints.json (created automatically)
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/ipriyanshusharmaz/CampusCare_PythonProject.git
```

**2. Navigate to the project folder**

```bash
cd CampusCare_PythonProject
```

**3. Run the Python program**

```bash
python campuscare.py
```

Make sure Python 3.10 or later is installed on your system.

## 🚀 How It Works

1. Run the program.
2. Select an option from the main menu.
3. Register a complaint by entering the required details.
4. Receive a unique complaint ID.
5. Track the complaint using your ID and enrollment number.
6. Administrators can log in to manage complaints and update their status.

## 📊 Priority Management

| Urgency | Assigned Priority |
|---|---|
| Emergency | High |
| Urgent | High |
| Normal | Medium |
| Minor | Low |

Complaints are displayed with higher-priority issues first.

## 🔐 Admin Access

The project includes a demonstration administrator login.

**Demo PIN:** `ADMIN123`

Admin functionalities:
- View all registered complaints.
- Update complaint status.
- Add optional resolution notes.
- View complaint statistics.

*Note: The current administrator PIN is for demonstration purposes only and is not secure authentication.*

## 🎯 Learning Outcomes

Through this project, we explored and implemented:

- Variables and data types
- Conditional statements
- Loops
- Functions
- Lists, dictionaries, tuples, and sets
- File handling
- JSON operations
- Exception handling
- Basic data analysis and priority management

## 🔮 Future Improvements

- Develop a web-based interface.
- Integrate a database such as SQLite or PostgreSQL.
- Add secure student and administrator authentication.
- Introduce email or real-time notifications.
- Add complaint attachments and dashboards.
- Implement department-wise complaint assignment.

## 👨‍💻 Team Members

**Bennett University | Batch 10 | Section 5**

| Name | Enrollment Number |
|---|---|
| Akshat Bhatt | S26CSEU0334 |
| Abhinav Singh | S26CSEU0343 |
| Priyanshu Kumar Sharma | S26CSEU0344 |
| Dhruv Pachauri | S26CSEU0347 |
| Subh Jain | S26CSEU0336 |

## 🎓 Academic Information

- **University:** Bennett University
- **School:** School of Computer Science Engineering and Technology
- **Course:** Computational Thinking and Programming
- **Course Code:** 2026CSAE100
- **Academic Year:** 2026–27

---

## ⭐ Conclusion

CampusCare is a beginner-friendly Python project demonstrating how programming concepts can be applied to solve real-world campus problems.

Our goal is to make campus complaint registration and management more organized, accessible, and efficient.

**Thanks for visiting CampusCare!** ❤️
