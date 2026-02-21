# FastAPI CRUD Service

Simple CRUD service built with FastAPI and SQLite.

## 🚀 Technologies

- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn

## 📦 Installation

```bash
pip install -r requirements.txt
```

## ▶ Run server

```bash
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

## 📌 Available Endpoints

- POST /items/ — Create item
- GET /items/ — Get all items
- PUT /items/{item_id} — Update item
- DELETE /items/{item_id} — Delete item

## 🗄 Database

SQLite database file:
```
test.db
```

---

Author: Zhuldyz Murat