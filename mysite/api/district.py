from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import District
from mysite.database.schema import DistrictInputSchema,DistrictOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

district_router = APIRouter(prefix='/district',tags=['District'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@district_router.post('/',response_model=DistrictOutSchema)
async def create_review(review:DistrictInputSchema,db: Session = Depends(get_db)):
    review_db = District(**review.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db


@district_router.get('/',response_model=List[DistrictOutSchema])
async def list_review(db: Session = Depends(get_db)):
     return db.query(District).all()

@district_router.get('/{district.id}/',response_model=DistrictOutSchema)
async def detail_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(District).filter(District.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей',status_code=400)

    return review_db


@district_router.put('/{district.id}/',response_model=dict)
async def update_review(review_id: int, review: DistrictInputSchema ,
                          db: Session = Depends(get_db)):
    review_db =  db.query(District).filter(District.id==review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    for review_key,review_value in review.dict().items():
        setattr(review_db,review_key,review_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Категори озгорулду'}


@district_router.delete('/{district.id}/',response_model=dict)
async def delete_review(review_id: int,db: Session = Depends(get_db)):
    review_db = db.query(District).filter(District.id == review_id).first()
    if not review_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей', status_code=400)

    db.delete(review_db)
    db.commit()
    return {'massage': 'категории удален'}
