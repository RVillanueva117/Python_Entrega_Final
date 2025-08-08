from django.shortcuts import render
from django.http import HttpResponse
from AppCoder.models import Curso
from django.template import loader
from AppCoder.forms import CursoFormulario
from AppCoder.models import Alumno
from .models import Profesor
from AppCoder.forms import Profesor as profesor_formulario
from AppCoder.models import Profesor
Profesor.objects.all()
from django.shortcuts import redirect
from .forms import profesor_formulario
from AppCoder.forms import alumno_formulario
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import authenticate, login
from .forms import CustomLoginForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .forms import UserEditForm
from django.contrib.auth.decorators import login_required


def inicio(request):
    return render(request, "AppCoder/padre.html")

def cursos(request):
    cursos = Curso.objects.all()
    dicc = {"cursos": cursos}
    plantilla = loader.get_template('AppCoder/cursos.html')
    documento = plantilla.render(dicc)
    return HttpResponse(documento)
    

def alta_curso(request):
    if request.method == "POST":
        formulario = CursoFormulario(request.POST)
        if formulario.is_valid():
            info = formulario.cleaned_data
            curso = Curso(nombre=info["nombre"], camada=info["camada"])
            curso.save()
            return render(request, "AppCoder/inicio.html", {"mensaje": "Curso creado correctamente"})
    else:
        formulario = CursoFormulario()
    
    return render(request, "AppCoder/alta_curso.html", {"formulario": formulario})


def buscar_curso(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        if nombre:
            cursos = Curso.objects.filter(nombre__icontains=nombre)
            if cursos.exists():
                return render(request, "resultado_busqueda_curso.html", {"cursos": cursos})
            else:
                return HttpResponse("No se encontraron cursos con ese nombre.")
    return render(request, "AppCoder/buscar_curso.html")


def profesores(request):
    profesores = Profesor.objects.all()
    return render(request, "AppCoder/profesores.html", {"profesores": profesores})

def buscar_profesor(request):
    if request.method == "POST":
        apellido = request.POST.get("apellido", "").strip()
        print("Apellido recibido:", apellido)  # debug opcional
        profesores = Profesor.objects.filter(apellido__icontains=apellido)
        return render(request, "AppCoder/resultado_busqueda_profesor.html", {
            "profesores": profesores,
            "apellido": apellido
        })
    else:
        return render(request, "AppCoder/buscar_profesor.html")

def alta_profesor(request):
    if request.method == "POST":
        formulario = profesor_formulario(request.POST)
        if formulario.is_valid():
            data = formulario.cleaned_data
            profesor = Profesor(**data)
            profesor.save()
            return HttpResponse("Profesor creado exitosamente")
    else:
        formulario = profesor_formulario()

    return render(request, "AppCoder/alta_profesor.html", {"formulario": formulario})

def lista_profesor(request):
    profesores = Profesor.objects.all()
    return render(request, "AppCoder/profesores.html", {"profesores": profesores})

def alumnos(request):
    print(">>> Vista alumnos ejecutada <<<") 
    alumnos = Alumno.objects.all()
    return render(request, "AppCoder/alumnos.html", {"alumnos": alumnos})

def buscar_alumno(request):
    if request.method == "POST":
        documento = request.POST.get("documento")

        try:
            alumno = Alumno.objects.get(documento=documento)
        except Alumno.DoesNotExist:
            alumno = None

        return render(request, "AppCoder/resultado_busqueda_alumno.html", {"alumno": alumno, "documento": documento})

    return render(request, "AppCoder/buscar_alumno.html")

def alta_alumno(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        apellido = request.POST.get("apellido")
        documento = request.POST.get("documento")
        fecha_nacimiento = request.POST.get("fecha_nacimiento")
        email = request.POST.get("email")
        edad = request.POST.get("edad")

        alumno = Alumno(
            nombre=nombre,
            apellido=apellido,
            documento=documento,
            fecha_nacimiento=fecha_nacimiento,
            email=email,
            edad=edad
        )
        alumno.save()
   

    return render(request, "AppCoder/alta_alumno.html")



def contacto(request):
    return render (request, "AppCoder/contacto.html")


def curso_formulario(request):
    if request.method == "POST":
        mi_formulario = CursoFormulario(request.POST)
        if mi_formulario.is_valid():
            datos = mi_formulario.cleaned_data  
            curso = Curso(nombre=datos['nombre'], camada=datos['camada'])
            curso.save()
            return HttpResponse(f"Curso {curso.nombre} creado con éxito.")
    else:
        mi_formulario = CursoFormulario()

    return render(request, "AppCoder/curso_formulario.html", {"formulario": mi_formulario})




def buscar(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        if nombre:
            cursos = Curso.objects.filter(nombre__icontains=nombre)
            return render(request, "AppCoder/resultado_busqueda.html", {"cursos": cursos})
        else:
            return HttpResponse("Debes ingresar un nombre para buscar.")
        
        
def eliminar_curso(request, id):
    curso = Curso.objects.get(id=id)
    curso.delete()
    return redirect('cursos')

def eliminar_alumno(request, id):
    alumno = Alumno.objects.get(id=id)
    alumno.delete()
    return redirect('alumnos')  

def eliminar_profesor(request, id):
    profesor = Profesor.objects.get(id=id)
    profesor.delete()
    return redirect('profesores')


from django.shortcuts import render, get_object_or_404, redirect
from AppCoder.models import Curso   
from AppCoder.forms import CursoFormulario


def editar_curso(request, id):
    curso = get_object_or_404(Curso, id=id)

    if request.method == "POST":
        formulario = CursoFormulario(request.POST, instance=curso)
        if formulario.is_valid():
            formulario.save()
            return redirect('cursos') 
    else:
        formulario = CursoFormulario(instance=curso)

    return render(request, "AppCoder/editar_curso.html", {"formulario": formulario})

def editar_profesor(request, id):
    profesor = get_object_or_404(Profesor, id=id)

    if request.method == "POST":
        formulario = profesor_formulario(request.POST, instance=profesor)
        if formulario.is_valid():
            formulario.save()
            return redirect('profesores')  
    else:
        formulario = profesor_formulario(instance=profesor)

    return render(request, "AppCoder/editar_profesor.html", {"formulario": formulario})


def editar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)

    if request.method == "POST":
        formulario = alumno_formulario(request.POST, instance=alumno)
        if formulario.is_valid():
            formulario.save()
            return redirect('alumnos')  
    else:
        formulario = alumno_formulario(instance=alumno)

    return render(request, "AppCoder/editar_alumno.html", {"formulario": formulario})

def resultado_busqueda(request):
    camada = request.GET.get("camada", "")
    if camada.isdigit():  
        cursos = Curso.objects.filter(camada=int(camada))
    else:
        cursos = []  

    return render(request, "AppCoder/resultado_busqueda.html", {"cursos": cursos, "camada": camada})



def login_request(request):
    if request.method == "POST":
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            return render(request, "AppCoder/inicio.html", {"mensaje": f"Bienvenido {usuario}"})
    else:
        form = CustomLoginForm()
    return render(request, "AppCoder/login.html", {"form": form})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "AppCoder/inicio.html", {"mensaje": "Usuario creado exitosamente"})
    else:
        form = UserCreationForm()
    return render(request, "AppCoder/register.html", {"form": form})

@login_required
def editar_perfil( request ):

    usuario = request.user

    if request.method == "POST":        

        miFormulario = UserEditForm(request.POST)

        if miFormulario.is_valid():

            informacion = miFormulario.cleaned_data

            usuario.email = informacion["email"]

            password = informacion["password1"]

            usuario.set_password(password)

            usuario.save()

            return render(request, "AppCoder/inicio.html")            

 

    else:

        miFormulario = UserEditForm(initial={'email':usuario.email})

    

    return render(request, "AppCoder/editar_perfil.html" ,{"miFormulario":miFormulario, "usuario":usuario})

