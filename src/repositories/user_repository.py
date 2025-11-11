from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from src.models.user import User
from src.repositories.base_repository import BaseRepository

class UserRepository(BaseRepository[User]):
    def __init__(self, db: Session):
        super().__init__(User, db)

    def get_by_email(self, email: str) -> Optional[User]:
        return self.db.query(User).filter(User.email == email).first()

    def email_exists(self, email: str) -> bool:
        return self.db.query(User).filter(User.email == email).count() > 0

    def create_user(self, name: str, email: str) -> User:
        user = User(name=name, email=email )
        return self.create(user)

    def update_user(self, id: int, name: Optional[str] = None, email: Optional[str] = None) -> Optional[User]:
        update_data = {}
        if name is not None:
            update_data["name"] = name
        if email is not None:
            update_data["email"] = email

        return self.update(id, update_data)

    def delete_user(self, id: int) -> bool:
        return self.delete(id)
    
    def get_user_by_id(self, id: int) -> Optional[User]:
        return self.get_by_id(id)
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        return self.get_by_email(email)

    def get_all_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        return self.get_all(skip, limit)

    