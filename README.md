# 💳 BillX – Smart Canteen Billing & Sales Tracker

BillX is a lightweight web application designed to manage and track food sales in the SRM University canteen. It helps monitor dishes, quantities sold, and total revenue in a simple and efficient way.

---

## 🚀 Features

* 🍽️ Add dishes with price and quantity
* 📊 Track total items sold
* 💰 Calculate total revenue automatically
* ⚡ Fast and simple interface
* 📦 Lightweight (no database required)

---

## 🧠 Use Case

BillX is designed for small-scale food counters or canteens where:

* Manual billing is inefficient
* Quick sales tracking is needed
* Insights on daily food sales are useful

---

## 🛠️ Tech Stack

* **Frontend:** HTML, JavaScript
* **Backend:** Python (Flask)
* **Data Storage:** JSON file

---

## 📂 Project Structure

```
billx/
│
├── backend/
│   └── app.py
├── frontend/
│   └── index.html
├── data/
│   └── data.json
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/billx.git
cd billx
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the backend server

```
cd backend
python app.py
```

### 4. Open frontend

Open `frontend/index.html` in your browser

---

## 📊 How It Works

1. Enter dish name, quantity, and price
2. Click **Add Dish**
3. Click **Get Summary** to view:

   * Total items sold
   * Total revenue

---

## ⚠️ Note

* This project uses a JSON file instead of a database for simplicity
* Suitable for learning, prototypes, and small-scale use

---

## 🙏 Credits

Developed by **Dheventh SJ**

If you use or modify this project, please give proper credit.

---

## 🌟 Future Improvements

* Database integration (MySQL / MongoDB)
* Authentication system
* Admin dashboard
* Sales analytics & charts
* Deployment (live web app)

---
