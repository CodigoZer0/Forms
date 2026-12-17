from django.shortcuts import render
from .forms import RegistroForm
 
def register_view(request):
    form = RegistroForm(request.POST or None)
    if form.is_valid():
        print(form.cleaned_data)
        form.save()
    return render(request, "forms.html", {"form":form})
