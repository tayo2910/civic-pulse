from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel


class CRUDBase:
    def __init__(self, model, create_schema: type[BaseModel], update_schema: type[BaseModel], out_schema: type[BaseModel]):
        self.model = model
        self.create_schema = create_schema
        self.update_schema = update_schema
        self.out_schema = out_schema

    def list(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(self.model).offset(skip).limit(limit).all()

    def get(self, db: Session, id: UUID):
        obj = db.query(self.model).get(id)
        if not obj:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{self.model.__name__} not found")
        return obj

    def create(self, db: Session, data: BaseModel, **extra):
        obj = self.model(**data.model_dump(), **extra)
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def update(self, db: Session, id: UUID, data: BaseModel):
        obj = self.get(db, id)
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(obj, key, value)
        db.commit()
        db.refresh(obj)
        return obj

    def delete(self, db: Session, id: UUID):
        obj = self.get(db, id)
        db.delete(obj)
        db.commit()
        return {"ok": True}
