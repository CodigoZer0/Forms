from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()

class RegistroForm(forms.ModelForm):
    
    class Meta:
        help_texts = {
            "username": None,
            }
        model = User
        fields = ["username", "email", "password"]
        labels = {
        "username":  "Nombre de usuario",
        "email":   "Correo",
        "password":    "Contraseña" 
        }
        widgets = {
            "password": forms.PasswordInput(),
        }

    def clean_username(self, *args, **kwargs):
        username = self.cleaned_data.get("username")
        if " " in username:
            raise forms.ValidationError("El nombre de usuario no puede contener espacios")
        return username
    def clean_password(self, *args, **kwargs):
        password = self.cleaned_data.get("password")
        if " " in password:
            raise forms.ValidationError("La contraseña no puede contener espacios")
        if len(password) < 12:
            raise forms.ValidationError("La contraseña debe tener al menos 12 caracteres")         
        return password
            

        
