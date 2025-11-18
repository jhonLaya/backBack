from django.contrib.auth import get_user_model
from acom_api.base.repository_base import BaseRepository

class UserRepository(BaseRepository):
    model =get_user_model()

    def user_exists(self, username=None, email=None):
        """
        Verifica si un usuario existe en la base de datos, por username o email.
        """
        if username and self.model.objects.filter(username=username).exists():
            return "username"
        if email and self.model.objects.filter(email=email).exists():
            return "email"
        return None