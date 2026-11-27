from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render


def inicio(request):
    """Página principal pública para cualquier visitante."""
    return render(request, 'inicio.html')


def vista_login(request):
    """Inicia sesión y redirige al panel si el usuario ya está autenticado."""
    if request.user.is_authenticated:
        return redirect('panel')

    if request.method == 'POST':
        usuario = request.POST.get('username')
        clave = request.POST.get('password')

        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)
            return redirect('panel')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'login.html')


@login_required
def panel(request):
    """Sección protegida: si no hay sesión activa, redirige a LOGIN_URL."""
    return render(request, 'panel.html')


def vista_logout(request):
    """Cierra la sesión y vuelve a la página principal."""
    if request.method == 'POST':
        logout(request)
    return redirect('inicio')