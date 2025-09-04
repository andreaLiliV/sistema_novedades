from django.urls import path
from .views import inicio_sesion, logout_view, panel_editor, panel_consultor, panel_admin

urlpatterns = [
    path('', inicio_sesion, name="inicio_sesion"),
    path("logout/", logout_view, name="logout"),
    path("editor/", panel_editor, name="panel_editor"),
    path("consultor/", panel_consultor, name="panel_consultor"),
    path("admin-panel/", panel_admin, name="panel_admin"),
]