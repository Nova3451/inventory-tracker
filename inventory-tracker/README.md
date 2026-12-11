# IT Asset Inventory Tracker

A web-based IT Asset Management application built with Flask and SQLite for managing technology inventory within an organization.

---

## Project Overview

This project was developed as part of a Computer Systems Technician portfolio project targeting **CGI**, a global IT consulting and technology services company.

The application helps IT departments track and manage technology assets from a single dashboard. It provides inventory management functionality that replaces spreadsheets and manual tracking methods with a centralized system.

---

## Industry Challenge

Organizations often struggle to maintain accurate records of their IT assets, including laptops, desktops, servers, printers, and networking equipment.

Common challenges include:

- Lost or missing devices
- Outdated inventory records
- Difficulty tracking assigned equipment
- Lack of visibility into asset status
- Time-consuming inventory audits

This application addresses those challenges by providing a searchable, centralized asset inventory system.

---

## Features

### Asset Management

✅ Add new IT assets

✅ Automatically generate unique Asset IDs

✅ Edit existing asset information

✅ Delete assets that are no longer required

---

### Asset Tracking

✅ Track asset status

- Available
- Assigned
- Retired

✅ Track assigned users

✅ Track physical locations

✅ Store serial numbers

---

### Dashboard & Reporting

✅ Inventory dashboard

✅ Real-time statistics

- Total Assets
- Available Assets
- Assigned Assets
- Retired Assets

✅ Search and filter assets

✅ Export inventory to CSV

---

### Responsive Interface

✅ Mobile-friendly design

✅ Bootstrap-based UI

✅ Professional dashboard layout

✅ Flash notifications for user actions

---

## Technology Stack

### Backend

- Python 3
- Flask
- SQLite
- SQLAlchemy

### Frontend

- HTML5
- CSS3
- Bootstrap 5
- Jinja2 Templates

### Database

- SQLite

---

## Project Structure

```text
inventory-tracker/
│
├── app.py
├── models.py
├── requirements.txt
│
├── instance/
│   └── inventory.db
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── add_asset.html
│   └── edit_asset.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/inventory-tracker.git
```

```bash
cd inventory-tracker
```

---

### 2. Create Virtual Environment

Windows:

```bash
python -m venv venv
```

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

### 3. Install Requirements

```bash
pip install -r requirements.txt
```

---

### 4. Start Application

```bash
python app.py
```

---

### 5. Open Browser

Visit:

```text
http://127.0.0.1:5000
```

---

## Sample Asset Record

| Field | Example |
|---------|---------|
| Asset ID | 1001 |
| Asset Name | Dell Latitude 5440 |
| Category | Laptop |
| Serial Number | DL5440-12345 |
| Assigned User | John Smith |
| Location | Toronto Office |
| Status | Assigned |

---

## Future Improvements

Given more development time, future versions could include:

- User authentication
- Role-based permissions
- Asset warranty tracking
- Asset lifecycle management
- Barcode / QR code scanning
- Import from CSV
- Asset audit reports
- Email notifications
- REST API integration
- Cloud deployment (Azure)

---

## Screenshots

### Dashboard
Displays overall inventory statistics and asset records.

### Add Asset
Allows users to register new IT assets.

### Edit Asset
Allows users to update asset information and status.

### CSV Export
Exports inventory data for reporting and auditing purposes.

---

## Learning Outcomes

This project demonstrates practical skills in:

- Database Design
- IT Asset Management
- Web Application Development
- Python Programming
- CRUD Operations
- Data Export and Reporting
- Front-End Development
- Responsive Design
- Git Version Control

---

## Author

**Xander Boudreau**

Computer Systems Technician

Employer-Targeted Portfolio Project

Target Employer: CGI

---