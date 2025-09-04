
#1. IMPORTACIÓN DE LIBRERÍAS DE AUTENTICACIÓN
#1.1 authenticate(request, username=..., password=....) -> valida credenciales
#1.2 login(request, user) -> inicia sesión, crea cookie de sesión
#1.3 logout(request) -> cierra sesión, borra cookie
from django.contrib.auth import authenticate, login, logout

#2. IMPORTACIÓN DE LIBRERÍAS DE REDIRECCIÓN
#2.1 render(...) -> pinta el template html
#2.2 redirect(nombre de la url) -> redirige a una ruta por su name
from django.shortcuts import render, redirect

#3. IMPORTACIÓN MODELO ESTÁNDAR USER DJANGO
from django.contrib.auth.models import User

#4. IMPORTACIÓN DECORADOR -> para exigir que la vista solo sea accesible si hay sesión activa.
from django.contrib.auth.decorators import login_required

#5. IMPORTANCIÓN MODELO PROFILE DEL PROYECTO (CREADO EN MODELS)
from core.models import Profile


#6.FUNCIONES

#6.1 Función inició de sesión -> maneja el inicio de sesión del proyecto, envía request de login
def inicio_sesion(request):
    if request.method == "POST": #REQUEST.METHOD -> Cómo llegó el mensaje (GET o POST), con POST envío datos (email y contraseña)
        
        #Lee los campos del form (email y password)
        email = (request.POST.get("email") or "").strip().lower() #strip().lower() normaliza el email (sin espacios y en minúscula).
        password = request.POST.get("password") or ""

        # Buscar username por email (User estándar autentica por username)
        # DESGLOSANDO LÍNEA DE CÓDIGO:
        # User.objects -> Es el “manager” del modelo User. Te permite hacer consultas a la tabla auth_user.
        # .filter(...) -> Pide a la BD “tráeme los usuarios que cumplan esta condición”.
        # email__iexact=email -> Es la condición, email → columna email de auth_user, __iexact → igualdad sin distinguir mayúsculas/minúsculas (“case-insensitive”).
        # first() -> Toma el primer resultado
        user_obj = User.objects.filter(email__iexact=email).first()


        # DESGLOSANDO LÍNEA DE CÓDIGO:
        # authenticate(...) -> Toma credenciales (usuario y contraseña), devuelve un objeto user si la contraseña es correcta y el usuario está activo.
        # authenticate devuelve None si no existe la clave o la clave no coincide (si falla)
        # Cabe destacar que, Django utiliza el username y no el email, esto lo hace de manera estándar.
        # request -> petición actual
        # username -> el nombre de usuario (string) que Django usa para identificar al usuario.
        # password -> la contraseña que se envió en el formulario.
        user = authenticate(request, username=user_obj.username, password=password) if user_obj else None

        if user: #Si las credenciales son correctas
            login(request, user) # Crea la sesión

            #DESGLOSANDO LÍNEA DE CÓDIGO
            # Se puede leer así: “tráeme el Profile de este user; si no existe, créalo ahora”.
            # Profile.objects.get_or_create(...) -> busca un registro que cumpla la condición
            # Le pasamos user=user, o sea: “el perfil cuyo user sea este usuario”.
            # Si ya existe, te lo devuelve.
            # Si no existe, lo crea con los valores por defecto del modelo (role incluido) y luego te lo devuelve.
            # get_or_create devuelve una tupla: (objeto, creado)
            # objeto → el Profile encontrado o recién creado, creado → True si lo tuvo que crear; False si ya existía.
            # profile, _ = ... -> usamos un guion bajo _ para ignorar ese segundo valor porque no lo necesitamos ahora.
            profile, _ = Profile.objects.get_or_create(user=user)

            # Redirige según rol
            if profile.role == Profile.ROLE_EDITOR: #Si el usuario tiene rol de editor, manda a panel de editor
                return redirect("panel_editor")
            if profile.role == Profile.ROLE_CONSULTOR: #Si el usuario tiene rol de consultor, manda a panel de consultor
                return redirect("panel_consultor")
            if profile.role == Profile.ROLE_ADMIN: #Si el usuario tiene rol de admin, manda a panel de admin
                return redirect("panel_admin")
            return redirect("panel_consultor")  # Por defecto

        #RENDER: arma el html final, toma el archivo inicio_sesion.html y le inyecta datos, ejemplo: {"error": "..."}
        return render(request, "core/inicio_sesion.html", {"error": "Credenciales inválidas"}) #Si la validación falla, mostrar error en el formulario

    # GET → solo muestra el formulario vacío
    return render(request, "core/inicio_sesion.html")

#Función para desloguearse
def logout_view(request):
    logout(request)
    return redirect("inicio_sesion")

@login_required #Indica que son páginas que sólo deben ver usuarios que han iniciado sesión
def panel_editor(request):
    return render(request, "core/panel_editor.html", {
        "user_obj": request.user, #quién es
        "role": request.user.profile.role, #su rol
    })

@login_required #Indica que son páginas que sólo deben ver usuarios que han iniciado sesión
def panel_consultor(request):
    return render(request, "core/panel_consultor.html", {
        "user_obj": request.user, #quién es
        "role": request.user.profile.role, #su rol
    })

@login_required #Indica que son páginas que sólo deben ver usuarios que han iniciado sesión
def panel_admin(request):
    return render(request, "core/panel_admin.html", {
        "user_obj": request.user, #quién es
        "role": request.user.profile.role, #su rol
    })
