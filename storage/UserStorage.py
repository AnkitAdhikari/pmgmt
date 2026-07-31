# create user storage
from schemas.user import User


class UserStorage:
    def __init__(self):
        self.users: list[User] = []
        self.next_id = 1

    def add_user(self, user: User):
        user.id = self.next_id
        self.users.append(user)
        self.next_id += 1
        return user

    def get_users(self):
        return self.users

    def get_user(self, user_id: int) -> User | None:
        for user in self.users:
            if user.id == user_id:
                return user
        return None

    def get_user_by_username(self, username: str) -> User | None:
        for user in self.users:
            if user.username == username:
                return user
        return None

    def update_user(self, user_id: int, user: User):
        user_to_update = self.get_user(user_id)
        if user_to_update:
            user_to_update.username = user.username
            user_to_update.email = user.email
            return user_to_update
        return None

    def delete_user(self, user_id: int):
        user = self.get_user(user_id)
        if user:
            self.users.remove(user)
            return user
        return None
