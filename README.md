# NayePankh Foundation Management System

## 📌 Overview

NayePankh Foundation Management System is a Python-based desktop application developed using **Tkinter** and **SQLite**. The project helps NGOs manage volunteers and donations efficiently through a simple graphical user interface.

This project was developed as part of an internship project to demonstrate how Python can be used to automate NGO operations.

---

## ✨ Features

### Volunteer Management

* Add new volunteers
* View all volunteers
* Search volunteers by name
* Update volunteer information
* Delete volunteer records

### Donation Management

* Add donor information
* Record donation amounts
* Track total donations

### Data Management

* SQLite database integration
* Automatic data storage
* Real-time record updates

### Reporting

* Export volunteer data to CSV
* Generate donation summaries

---

## 🛠 Technologies Used

* Python 3
* Tkinter
* SQLite3
* Pandas
* CSV

---

## 📂 Project Structure

```text
NayePankh-Foundation-System/
│
├── main.py
├── ngo.db
├── README.md
└── volunteers.csv
```

---

## 🗄 Database Tables

### Volunteers Table

| Field  | Type    |
| ------ | ------- |
| id     | Integer |
| name   | Text    |
| phone  | Text    |
| email  | Text    |
| skills | Text    |

### Donations Table

| Field  | Type    |
| ------ | ------- |
| id     | Integer |
| donor  | Text    |
| amount | Real    |

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/NayePankh-Foundation-System.git
cd NayePankh-Foundation-System
```

### Install Dependencies

```bash
pip install pandas
```

### Run Application

```bash
python main.py
```

---

## 📸 Screenshots

### Main Dashboard

Add a screenshot here.

### Volunteer Management

Add a screenshot here.

### Donation Management

Add a screenshot here.

---

## 🎯 Future Improvements

* Login Authentication
* Event Management Module
* PDF Report Generation
* Email Notifications
* Data Analytics Dashboard
* AI-Based Donation Prediction

---

## 💡 Use Case

This application can be used by NGOs and social organizations to:

* Manage volunteers
* Maintain donor records
* Track donations
* Reduce manual paperwork
* Improve operational efficiency

---

## 👨‍💻 Author

**Ravi Kumar**

B.Tech Artificial Intelligence & Machine Learning

---

## 📄 License

This project is developed for educational and internship purposes.
