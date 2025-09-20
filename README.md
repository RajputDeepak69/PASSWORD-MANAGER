# 🔐 Password Manager

A beginner-friendly **Password Manager** built with **FastAPI (backend)** and a simple **HTML/JS frontend**.  
Passwords are stored securely in a local **SQLite database** and can be managed via a clean UI.

---
This is just a personal project of mine which i have created to solve my real problem. I'll make some future change and improvement ..... for sure 😁

## 🚀 Features
- ➕ Add new credentials (service, username, password)
- 📋 View saved entries in a table
- ❌ Delete entries with one click
- ⚡ Backend powered by FastAPI
- 🎨 Frontend styled with CSS (with Dark Mode toggle)
- 🗄 SQLite for persistent storage
- 🌐 CORS enabled for smooth frontend ↔ backend communication

---

## 📂 Project Structure
```
PASS-MANAGER/
│── backend/
│   ├── main.py          # FastAPI backend
│   ├── data.db          # SQLite database (auto-created)
│   ├── requirements.txt # Backend dependencies
│
│── frontend/
│   ├── index.html       # UI
│   ├── style.css        # Stylesheet (includes Dark Mode)
│
│── docker-compose.yml   # Runs frontend + backend together
│── README.md            # Project documentation
```

---

## ⚡ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/PASS-MANAGER.git
cd PASS-MANAGER
```

### 2. Run with Docker (recommended)
```bash
docker-compose up --build
```
- Backend → [http://localhost:8000](http://localhost:8000)  
- Frontend → [http://localhost:3000](http://localhost:3000)

### 3. Run manually (without Docker)

#### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

#### Frontend
Open `frontend/index.html` directly in your browser  
(or serve with **VSCode Live Server** / any static server).

---

## 🛠 API Endpoints

| Method | Endpoint              | Description           |
|--------|-----------------------|-----------------------|
| GET    | `/api/entries`        | List all entries      |
| POST   | `/api/entries`        | Add a new entry       |
| DELETE | `/api/entries/{id}`   | Delete an entry by ID |

---

## ⚙️ Backend Dependencies (`requirements.txt`)

```txt
fastapi
uvicorn
pydantic
```

---
Note:
- This is a minimal app for demo and testing. Passwords are stored in plaintext in SQLite (for learning)

## 📌 Future Improvements
- 🔒 Password encryption before saving
- ✏️ Update/edit entries
- 👤 Authentication (user login system)
- ☁️ Cloud/remote database support

---

## 👨‍💻 Author
  Deepak ✨  
Made using FastAPI & Vanilla JS
