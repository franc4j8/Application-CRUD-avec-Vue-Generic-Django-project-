
from django.urls import path
from .views import EmployeList,  EmployeAjout, EmployeEdit, EmployeDelete

urlpatterns = [
   path ('', EmployeList.as_view(), name="employe-list"),
   path('ajout/', EmployeAjout.as_view(), name="employe-ajout"),
   path('editer/<int:pk>/', EmployeEdit.as_view(), name='employe-edit'),
   path('delete/<int:pk>/', EmployeDelete.as_view(), name='employe-delete')
]