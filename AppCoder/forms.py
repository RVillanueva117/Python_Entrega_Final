from django import forms
from .models import Curso, Profesor
from .models import Alumno
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User


class CursoFormulario(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['nombre', 'camada']

class profesor_formulario(forms.ModelForm):
    class Meta:
        model = Profesor
        fields = ['nombre', 'apellido', 'documento', 'email']

class alumno_formulario(forms.ModelForm):
    class Meta:
        model = Alumno
        fields = ['nombre', 'apellido', 'documento', 'fecha_nacimiento', 'email', 'edad']

class CustomLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super(CustomLoginForm, self).__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'autocomplete': 'off',
            'value': ''
        })
        self.fields['password'].widget.attrs.update({
            'autocomplete': 'new-password',
            'value': ''
        })        

class UserEditForm(UserCreationForm):
    email = forms.EmailField(label="Modificar Email")
    password1 = forms.CharField(label="Modificar Contraseña", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Repetir Contraseña", widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['email', 'password1', 'password2']
        help_texts = help_texts = {k: "" for k in fields}

