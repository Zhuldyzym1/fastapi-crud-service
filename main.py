from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
import models

# создаём таблицы в базе
Base.metadata.create_all(bind=engine)

app = FastAPI()


# зависимость для подключения к базе
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@app.post("/items/")
def create_item(title: str, description: str, db: Session = Depends(get_db)):
    item = models.Item(title=title, description=description)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


# READ
@app.get("/items/")
def read_items(db: Session = Depends(get_db)):
    return db.query(models.Item).all()


# UPDATE
@app.put("/items/{item_id}")
def update_item(item_id: int, title: str, description: str, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        return {"error": "Item not found"}
    item.title = title
    item.description = description
    db.commit()
    db.refresh(item)
    return item


# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        return {"error": "Item not found"}
    db.delete(item)
    db.commit()
    return {"message": "Item deleted"}