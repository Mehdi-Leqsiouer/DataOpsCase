from models.user import UserModel
from fastapi import HTTPException
from typing import Union
import logging


class UserService:
    @classmethod
    def create_user(cls, db, data) -> Union[UserModel, HTTPException]:
        """Create a new user"""
        try:
            user = UserModel(**data)
            db.add(user)
            db.commit()
            return user
        except Exception as e:
            logging.error(str(e))

    @classmethod
    def delete_user(cls, user_id, db) -> Union[None, HTTPException]:
        """Delete User

        Arguments:
        ----------
            db (Session): Database session.
            user_id: user id.

        Returns
        -------
            None.
        """
        user = db.query(UserModel).filter(UserModel.user_id == user_id)
        if not user.first():
            raise HTTPException(
                status_code=404, detail=f"The kb: {user_id} doesn't exist."
            )
        try:
            user.delete()
            db.commit()
            return

        except Exception as e:
            detail = f"An error occured while deleting the user: {e}"
            logging.info(detail)
            raise HTTPException(
                status_code=400,
                detail=detail,
            )

    @classmethod
    def get_user_by_id(cls, user_id, db) -> Union[UserModel, HTTPException]:
        """
        Get a USER by ID from the database.

        Arguments:
        ----------
            db (Session): Database session.
            user_id (int): ID of the user to retrieve.

        Returns:
        ---------
            Union[User, HTTPException]: Retrieved User object
             or HTTPException if not found or an error occurs.
        """
        user = db.query(UserModel).get(user_id)
        if not user:
            raise HTTPException(
                status_code=404, detail=f"The user: {user_id} doesn't exist"
            )
        try:
            return user
        except Exception as e:
            detail = f"An error occurred while retrieving the user: {e}"
            logging.info(detail)
            raise HTTPException(
                status_code=400,
                detail=detail,
            )
