from django.db import models # models -> Permite definir clases que representan tablas de base de datos
from django.contrib.auth.models import User #Importa modelo de autenticación estándar de Django

class Profile(models.Model): #Declara una nueva tabla en la base de datos, la tabla se llamará "core_profile, hereda de models.Model"
    #Cada fila de "core_profile" será un perfil de un usuario.

    #Constantes -> son los valores que se guardarán en la columna "role"
    ROLE_EDITOR = "EDITOR"
    ROLE_CONSULTOR = "CONSULTOR"
    ROLE_ADMIN = "ADMIN"

    #Esto hace que estos valores aparezcan como un Select.
    ROLE_CHOICES = [
        (ROLE_EDITOR, "Editor"),
        (ROLE_CONSULTOR, "Consultor"),
        (ROLE_ADMIN, "Admin"),
    ]

    #Relación uno a uno con el modelo User -> Significa que cada usuario tendrá un único perfil y cada perfil pertenece a un usuario.
    #on_delete=models.CASCADE → Si se borra el usuario, también se elimina el perfil.
    #related_name="profile" → Permite acceder al perfil desde el usuario
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")

    #Campo de tipo CharField (texto corto).
    #choices=ROLE_CHOICES -> sólo permite valores definidos en la lista (EDITOR, CONSULTOR, ADMIN)
    #default=ROLE_CONSULTOR -> Si no se especifa ROL, consultor será el por defecto
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_CONSULTOR)

    #Esto define cómo se verá el objeto en la consola o template
    def __str__(self):
        return f"{self.user.username} ({self.role})"


