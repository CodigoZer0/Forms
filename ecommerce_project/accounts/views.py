from django.shortcuts import render
from .forms import RegistroForm
 
def register_view(request):
    form = RegistroForm(request.POST or None)
    if form.is_valid():
        usuario = form.save(commit=False)
        usuario.set_password(form.cleaned_data["password"])
        usuario.save()
    return render(request, "forms.html", {"form":form})
