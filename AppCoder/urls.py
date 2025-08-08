from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [ 
    path('', views.inicio, name="inicio"),
   
   
    path('buscar_profesor', views.buscar_profesor, name='buscar_profesor'),
    path("alta_profesor", views.alta_profesor, name="alta_profesor"),
        path("alumnos/", views.alumnos, name="alumnos"),
    path("buscar_alumno", views.buscar_alumno, name="buscar_alumno"),
    path("alta_alumno", views.alta_alumno, name="alta_alumno"),
    path("cursos", views.cursos, name="cursos"),
    path("contacto", views.contacto, name="contacto"),
     #path('alta_curso/<nombre>', views.alta_curso),
    path("alta_curso", views.curso_formulario, name="alta_curso"),
    path('buscar_curso/', views.buscar_curso, name="buscar_curso"),
    path("buscar", views.buscar),
    path("profesores/", views.lista_profesor, name="profesores"),
    path("eliminar_curso/<int:id>", views.eliminar_curso, name="eliminar_curso"),
    path("eliminar_alumno/<int:id>", views.eliminar_alumno, name="eliminar_alumno"),
    path("eliminar_profesor/<int:id>", views.eliminar_profesor, name="eliminar_profesor"),
    path("editar_curso/<int:id>", views.editar_curso, name="editar_curso"),
    path("editar_curso/<int:id>", views.editar_curso, name="editar_curso"),
    path("editar_profesor/<int:id>", views.editar_profesor, name="editar_profesor"),
    path ("editar_alumno/<int:id>", views.editar_alumno, name="editar_alumno"),
    path("resultado_busqueda/", views.resultado_busqueda, name="resultado_busqueda"),
    path('login/', views.login_request, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', LogoutView.as_view(next_page='inicio'), name='logout'),
    path('editar_perfil/', views.editar_perfil, name='editar_perfil'),


    ]


