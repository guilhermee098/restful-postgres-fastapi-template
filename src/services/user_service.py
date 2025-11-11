from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from src.models.user import User
from src.schemas.user import UserCreate, UserUpdate, UserResponse
from src.repositories.user_repository import UserRepository

class UserService:

    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepository(db)

    def create_user(self, user_create: UserCreate) -> UserResponse:
        if self.user_repo.email_exists(user_create.email):
            raise ValueError(f"Email '{user_create.email}' is already in use.")
    
        try: 
            user = User(
                name=user_create.name,
                email=user_create.email
            )
            created_user = self.user_repo.create(user)

            return UserResponse.model_validate(created_user)
            
        except IntegrityError as e: 
            raise ValueError("Database error: Unable to create user.") from e
        
    def get_user_by_id(self, user_id: int) -> UserResponse:
        user = self.user_repo.get_user_by_id(user_id)

        if not user:
            return None
        
        return UserResponse.model_validate(user)
    
    def get_user_by_email(self, email: str) -> UserResponse:
        user = self.user_repo.get_user_by_email(email)

        if not user:
            return None

        return UserResponse.model_validate(user)

    def get_all_users(self, skip: int = 0, limit: int = 100) -> List[UserResponse]:

        if limit > 100:
            limit = 100

        users = self.user_repo.get_all_users(skip, limit)

        return [UserResponse.model_validate(user) for user in users]
    
    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        existing_user = self.user_repo.get_user_by_id(user_id)

        if not existing_user:
            return None
        
        if user_data.email and user_data.email != existing_user.email:
            if self.user_repo.email_exists(user_data.email):
                raise ValueError(f"Email '{user_data.email}' is already in use.")
        
        update_data = {}

        if user_data.name is not None:
            update_data["name"] = user_data.name
        if user_data.email is not None:
            update_data["email"] = user_data.email

        if not update_data:
            return UserResponse.model_validate(existing_user)
        
        try:
            updated_user = self.user_repo.update(user_id, update_data)

            if not updated_user:
                return None
            
            return UserResponse.model_validate(updated_user)
        except IntegrityError as e:
            raise ValueError("Database error: Unable to update user.") from e

    def delete_user(self, user_id: int) -> bool:
        return self.user_repo.delete(user_id)

    def get_user_count(self) -> int:
        return self.user_repo.count()