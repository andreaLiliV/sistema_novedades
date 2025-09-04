# IMPORTACIÓN DE APPCONFIG -> clase base que usa Django para configurar una app
from django.apps import AppConfig


class CoreConfig(AppConfig): #Declara la configuración de la app como "core".  Django utilizará esta clase para saber cómo inicializar la app
    default_auto_field = 'django.db.models.BigAutoField' #Define el tipo de clave primaria
    name = 'core'

    def ready(self): #Método que Django llama cuando la app está lista: el registro de apps y modelos ya está cargado.
        from . import signals  # registra las señales al iniciar Django
