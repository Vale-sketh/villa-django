import unicodedata
from urllib.parse import urlencode
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.db.models import Q
from .models import Solicitud
from .forms import SolicitudForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm  
from django.contrib import messages

def quitar_acentos(texto):
    texto = unicodedata.normalize('NFD', texto)
    texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
    return texto

def inicio(request):
    return render(request, 'inicio.html')

def gastronomia(request):
    return render(request, 'gastronomia.html')

def costumbres(request):
    return render(request, 'costumbres.html')

def artesanias(request):
    return render(request, 'artesanias.html')

def turismo(request):
    return render(request, 'turismo.html')

def ubicacion(request):
    return render(request, 'ubicacion.html')

def recetas(request):
    return render(request, 'recetas.html')

def mas_artesanias(request):
    return render(request, 'mas_artesanias.html')

def galeria(request):
    return render(request, 'galeria.html')

def mas_tradicion(request):
    return render(request, 'mas_tradicion.html')


def buscar(request):
    q = request.GET.get('q', '').strip().lower()

    paginas = [
        {'titulo': 'Inicio', 'descripcion': 'Villa de Allende turismo pueblo bienvenidos', 'imagen': 'img/inicio.jpg', 'palabras': 'inicio villa de allende turismo pueblo', 'url': '/'},
        {'titulo': 'Gastronomia', 'descripcion': 'Mole barbacoa tamales atole cafe comida tipica', 'imagen': 'img/gastronomia.jpg', 'palabras': 'gastronomia mole barbacoa tamales atole cafe comida tipica', 'url': '/gastronomia'},
        {'titulo': 'Recetas', 'descripcion': 'Recetas de barbacoa mole atole bunuelos tamales', 'imagen': 'img/recetas.jpg', 'palabras': 'recetas barbacoa mole atole bunuelos tamales cocina preparar', 'url': '/recetas'},
        {'titulo': 'Artesanias', 'descripcion': 'Bordados mazahuas barro palma madera blusas', 'imagen': 'img/artesanias.jpg', 'palabras': 'artesanias bordados mazahuas barro palma madera blusas', 'url': '/artesanias'},
        {'titulo': 'Mas Artesanias', 'descripcion': 'Blusas bordadas ollas de barro canastas cesteria', 'imagen': 'img/mas-artesanias.jpg', 'palabras': 'mas artesanias blusas bordadas ollas barro canastas cesteria', 'url': '/mas-artesanias'},
        {'titulo': 'Costumbres', 'descripcion': 'Tradiciones fiestas danzas dia de muertos semana santa', 'imagen': 'img/costumbres.jpg', 'palabras': 'costumbres tradiciones fiestas danzas dia de muertos semana santa', 'url': '/costumbres'},
        {'titulo': 'Turismo / Lugares', 'descripcion': 'Lugares turisticos de Villa de Allende', 'imagen': 'img/turismo.jpg', 'palabras': 'turismo lugares visitar pasear', 'url': '/turismo'},
        {'titulo': 'Chalmita', 'descripcion': 'Parque ecoturistico en San Ildefonso, ideal para senderismo.', 'imagen': 'turismo/imagenes/image33.jpg', 'palabras': 'chalmita parque ecoturistico san ildefonso senderismo turismo', 'url': '/turismo'},
        {'titulo': 'Presa de Villa de Allende', 'descripcion': 'Presa lancha paisaje agua pescar', 'imagen': 'img/presa.jpg', 'palabras': 'presa lancha paisaje agua pescar villa de allende', 'url': '/turismo'},
        {'titulo': 'Castillo Valle Escondido', 'descripcion': 'Castillo de Valle Escondido fotos paseo', 'imagen': 'turismo/imagenes/image35.jpg', 'palabras': 'castillo valle escondido fotos paseo', 'url': '/turismo'},
        {'titulo': 'Iglesia / Parroquia', 'descripcion': 'Iglesia principal parroquia centro plaza', 'imagen': 'img/iglesia.jpg', 'palabras': 'iglesia parroquia centro plaza templo', 'url': '/turismo'},
        {'titulo': 'Mirador Las Aguilas', 'descripcion': 'Mirador con vista panorámica a todo Villa de Allende.', 'imagen': 'turismo/imagenes/image35.jpg', 'palabras': 'castillo valle escondido fotos paseo', 'url': '/turismo'},
        
        {'titulo': 'Ubicacion', 'descripcion': 'Como llegar mapa Google Maps ubicacion', 'imagen': 'img/ubicacion.jpg', 'palabras': 'ubicacion mapa google maps llegar direccion como llegar', 'url': '/ubicacion'},
        {'titulo': 'Galeria', 'descripcion': 'Fotos de Villa de Allende paisajes fiestas', 'imagen': 'img/galeria.jpg', 'palabras': 'galeria fotos imagenes paisajes', 'url': '/galeria'},
        {'titulo': 'Mole', 'descripcion': 'Mole rojo mole verde comida tipica', 'imagen': 'img/mole.jpg', 'palabras': 'mole rojo verde comida', 'url': '/gastronomia'},
        {'titulo': 'Barbacoa', 'descripcion': 'Barbacoa de borrego consome tacos', 'imagen': 'img/barbacoa.jpg', 'palabras': 'barbacoa borrego consome tacos', 'url': '/gastronomia'},
        {'titulo': 'Tamales', 'descripcion': 'Tamales de mole rajas dulce', 'imagen': 'img/tamales.jpg', 'palabras': 'tamales mole rajas dulce', 'url': '/gastronomia'},
        {'titulo': 'Atole', 'descripcion': 'Atole de guayaba chocolate vainilla', 'imagen': 'img/atole.jpg', 'palabras': 'atole guayaba chocolate vainilla bebida caliente', 'url': '/gastronomia'},
        {'titulo': 'Bordados Mazahuas', 'descripcion': 'Bordados mazahuas blusas servilletas', 'imagen': 'img/bordados.jpg', 'palabras': 'bordados mazahuas blusas servilletas bordado', 'url': '/artesanias'},
        {'titulo': 'Barro', 'descripcion': 'Ollas de barro cazuelas artesanias de barro', 'imagen': 'img/barro.jpg', 'palabras': 'barro ollas cazuelas artesanias', 'url': '/artesanias'},
    ]

    resultados = []
    if q:
        for p in paginas:
            if q in p['titulo'].lower() or q in p['descripcion'].lower() or q in p['palabras'].lower():
                resultados.append(p)

    return render(request, 'buscar.html', {'q': q, 'paginas': resultados})

def formulario(request):
    if request.method == 'POST':
        form = SolicitudForm(request.POST)

        if form.is_valid():
            solicitud = form.save(commit=False)

            if request.user.is_authenticated:
                solicitud.usuario = request.user

            solicitud.save()
            messages.success(request, 'Tu comentario se envió correctamente.')
            request.session['mostrar_opciones_cuenta'] = True
            return redirect(
                'boleto_comentario',
                token=solicitud.boleto_token,
            )
    else:
        form = SolicitudForm()

    return render(request, 'formulario.html', {
        'form': form,
        'titulo': 'Nueva Solicitud',
        'mostrar_opciones_cuenta': request.session.pop(
            'mostrar_opciones_cuenta', False
        ),
    })

def boleto_comentario(request, token):
    solicitud = get_object_or_404(Solicitud, boleto_token=token)
    boleto = {
        'folio': solicitud.pk,
        'nombre': solicitud.nombre,
        'telefono': solicitud.telefono,
        'comentarios': solicitud.comentarios,
        'fecha': solicitud.fecha.strftime('%d/%m/%Y %H:%M'),
    }
    url_boleto = request.build_absolute_uri(
        reverse('boleto_comentario', kwargs={'token': token})
    )
    mensaje = (
        f"🎟️ Pase de visitante VILLA360\n"
        f"Folio: #{boleto['folio']}\n"
        f"Para: {boleto['nombre']}\n"
        f"Destino: Villa de Allende\n"
        f"Fecha: {boleto['fecha']}\n"
        f"Comentario: {boleto['comentarios'] or 'Comentario enviado'}\n"
        f"Ver boleto: {url_boleto}"
    )
    boleto['whatsapp_url'] = (
        f"https://wa.me/{boleto['telefono']}?{urlencode({'text': mensaje})}"
    )
    return render(request, 'boleto.html', {'boleto': boleto})
    
def registrarse(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, 'Tu cuenta fue creada correctamente.')
            return redirect('formulario')
    else:
        form = UserCreationForm()

    return render(request, 'registro.html', {'form': form})
def iniciar_sesion(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            return redirect('inicio')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})

@login_required(login_url='/iniciar-sesion/')
def mis_solicitudes(request):
    solicitudes = Solicitud.objects.filter(
        usuario=request.user
    ).order_by('-fecha')

    return render(request, 'mis_solicitudes.html', {
        'solicitudes': solicitudes
    })
def lista_solicitudes(request):
    solicitudes = Solicitud.objects.all().order_by('-fecha')
    return render(request, 'solicitudes.html', {'solicitudes': solicitudes})

def editar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)
    if request.method == 'POST':
        form = SolicitudForm(request.POST, instance=solicitud)
        if form.is_valid():
            form.save()
            return redirect('solicitudes')
    else:
        form = SolicitudForm(instance=solicitud)
    return render(request, 'formulario.html', {'form': form, 'titulo': 'Editar Solicitud'})

def eliminar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)
    if request.method == 'POST':
        solicitud.delete()
        return redirect('solicitudes')
    return render(request, 'eliminar.html', {'solicitud': solicitud})