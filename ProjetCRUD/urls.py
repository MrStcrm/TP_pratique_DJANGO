"""
URL configuration for ProjetCRUD project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from bibliotheque.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', accueilLivres, name='accueilLivres'),
    path('addLivres', addLivres, name='addLivres'),
    path('deleteLivres/<int:id>', deleteLivres, name='deleteLivres'),
    path('modifLivres/<int:id>', modifLivres, name='modifLivres'),
    path('modifierLivres/', updateLivres, name='modifierLivres'),

    path('emprunt/', accueilEmprunt, name='accueilEmprunt'),
    path('addEmprunt', addEmprunt, name='addEmprunt'),
    path('deleteEmprunt/<int:id>', deleteEmprunt, name='deleteEmprunt'),
    path('modifEmprunt/<int:id>', modifEmprunt, name='modifEmprunt'),
    path('modifierEmprunt/', updateEmprunt, name='modifierEmprunt'),
]
