from django.shortcuts import render
from .models import Employe
from .forms import EmployeForm
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

# def home(request):
#     return render(request, 'index.html')


# vue generique: class Employe
class EmployeList(ListView):
    model = Employe
    template_name = 'index.html'
    context_object_name = "employes"
    # paginate_by = 5

# class pour l'ajout
class EmployeAjout(CreateView):
    model = Employe
    form_class = EmployeForm
    template_name = 'index.html'
    success_url =reverse_lazy('employe-list')
    
# class de modification
class EmployeEdit(UpdateView):
    model = Employe
    form_class = EmployeForm
    template_name = 'index.html'
    success_url = reverse_lazy('employe-list')
    
# class supession
class EmployeDelete(DeleteView):
    model = Employe
    template_name = 'index.html'
    success_url = reverse_lazy('employe-list')