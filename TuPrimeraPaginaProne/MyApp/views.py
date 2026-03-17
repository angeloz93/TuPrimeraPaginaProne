from django.shortcuts import render

# MODULO PARA LAS VIEWS. MANEJAMOS LA LOGICA

from django.shortcuts import render
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm

def inicio(request):
    return render(request, "MyApp/inicio.html")

# Vista para procesar los 3 formularios de carga
def formularios(request):
    if request.method == "POST":
        if "btnAutor" in request.POST:
            form = AutorForm(request.POST)
            if form.is_valid():
                info = form.cleaned_data
                Autor(nombre=info['nombre'], apellido=info['apellido'], email=info['email']).save()
        elif "btnCategoria" in request.POST:
            form = CategoriaForm(request.POST)
            if form.is_valid():
                Categoria(nombre=form.cleaned_data['nombre']).save()
        elif "btnPost" in request.POST:
            form = PostForm(request.POST)
            if form.is_valid():
                info = form.cleaned_data
                Post(titulo=info['titulo'], sub_titulo=info['sub_titulo'], contenido=info['contenido']).save()
    
    return render(request, "MyApp/formularios.html", {
        "formAutor": AutorForm(),
        "formCat": CategoriaForm(),
        "formPost": PostForm()
    })

# Vista de Búsqueda
def buscar_post(request):
    return render(request, "MyApp/buscar_post.html")

def resultados_busqueda(request):
    if request.GET["titulo"]:
        titulo = request.GET["titulo"]
        posts = Post.objects.filter(titulo__icontains=titulo)
        return render(request, "MyApp/resultados.html", {"posts": posts, "titulo": titulo})
    return render(request, "MyApp/resultados.html", {"posts": []})