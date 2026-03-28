from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Property
from mysite.database.schema import PropertyInputSchema,PropertyOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

property_router = APIRouter(prefix='/property',tags=['Property'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@property_router.post('/',response_model=PropertyOutSchema)
async def create_review(review:PropertyInputSchema,db: Session = Depends(get_db)):
    review_db = Property(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db


@property_router.get('/',response_model=List[PropertyOutSchema])
async def list_review(db: Session = Depends(get_db)):
     return db.query(Property).all()

@property_router.get('/{property.id}/',response_model=PropertyOutSchema)
async def detail_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(Property).filter(Property.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей',status_code=400)

    return review_db


@property_router.put('/{property.id}/',response_model=dict)
async def update_review(review_id: int, review: PropertyInputSchema ,
                          db: Session = Depends(get_db)):
    review_db =  db.query(Property).filter(Property.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    for review_key,review_value in review.dict().items():
        setattr(review_db,review_key,review_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Категори озгорулду'}


@property_router.delete('/{property.id}/',response_model=dict)
async def delete_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(Property).filter(Property.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    db.delete(review_db)
    db.commit()
    return {'massage': 'категории удален'}
