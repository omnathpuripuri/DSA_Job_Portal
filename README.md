# 🎓 DSA Job Portal for Students & Recruiters

A web-based platform where **BCA/BTech students** can practice DSA questions and **recruiters** can view their problem-solving performance.

Built as a full-stack academic project for campus placements and learning purposes.

---

## 🚀 Features

### 👨‍🎓 Student Side

* Student login system
* View and practice DSA questions
* Track:

  * ✅ Total solved questions
  * 🟢 Easy / 🟠 Medium / 🔴 Hard counts
* Simple dashboard showing performance

### 🏢 Recruiter Side

* View list of students
* See number of solved questions
* Helps shortlist candidates based on coding activity

### ⚙️ Admin/Data

* SQLite database integration
* Stores students, questions, and performance data

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS, Bootstrap
* **Backend:** Python Flask
* **Database:** SQLite
* **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
JOB_PORTAL/
│── app.py
│── create_db.py
│── database.db
│── templates/
│    ├── layout.html
│    ├── index.html
│    ├── login.html
│    ├── dashboard.html
│    └── recruiter.html
│── README.md
```

---

## ⚡ How to Run Locally

### 1️⃣ Clone repository

```
git clone https://github.com/YOUR_USERNAME/dsa-job-portal.git
cd dsa-job-portal
```

### 2️⃣ Create virtual environment (optional but recommended)

```
python -m venv .venv
.venv\Scripts\activate
```

### 3️⃣ Install dependencies

```
pip install flask
```

### 4️⃣ Create database (run once)

```
python create_db.py
```

### 5️⃣ Start the server

```
python app.py
```

### 6️⃣ Open in browser

```
http://127.0.0.1:5000
```

---

## 🔑 Demo Login

```
Email: om@mail.com
Password: 123
```

---

## 🎯 Purpose of Project

This project demonstrates:

* Full-stack web development using Flask
* Database design and CRUD operations
* Session-based login system
* Real-world recruitment + coding practice concept

Useful for:

* 🎓 College major project
* 💼 Campus placement portfolio
* 🧠 Learning Flask & databases
