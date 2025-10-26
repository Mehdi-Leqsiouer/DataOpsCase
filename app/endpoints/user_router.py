import logging

from fastapi import APIRouter, HTTPException, Body, Depends
from schemas.user import UserSchema
from sqlalchemy.orm import Session
from settings.db import get_db
from starlette import status
from typing import Union
from services.user import UserService
from sqlalchemy.exc import IntegrityError

router = APIRouter()


# Routes
@router.post(
    "/user",
    response_model=UserSchema,
    status_code=status.HTTP_201_CREATED,
    tags=["user"],
)
def create_user(
    user_data: UserSchema = Body(...),
    db: Session = Depends(get_db),
) -> Union[UserSchema, HTTPException]:
    try:
        request = UserService.create_user(db, data=user_data.dict())
        return request
    except IntegrityError as e:
        logging.error(str(e))
        raise HTTPException(
            status_code=500, detail="The user already exist in the database"
        )
    except Exception as e:
        logging.error(str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/users/{user_id}",
    response_model=UserSchema,
    tags=["user"],
)
def get_user(user_id: int, db: Session = Depends(get_db)):
    try:
        return UserService.get_user_by_id(user_id, db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/users/{user_id}", response_model=None, tags=["user"])
def delete_user(
    user_id: int, db: Session = Depends(get_db)
) -> Union[str, HTTPException]:
    try:
        return UserService.delete_user(user_id, db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
