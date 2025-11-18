from django.contrib.auth import get_user_model
from django.db import transaction

class AuthRepository():
    model=  get_user_model()

    @transaction.atomic
    def register_user(self, data:dict):
        """register one user in db

        Args:
            data (dict): data to create a user
        """
        try:
            self.model.objects.create_user(
                username=data.get("username"),
                email=data.get("email"),
                password=data.get("password"),
                first_name=data.get("first_name"),
                last_name=data.get("last_name"),
            )
        except Exception as e:
            print(f"An error ocurred in user creation {e}")
        