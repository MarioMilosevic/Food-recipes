"""
URL configuration for foodrecipes project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from core.views.home import home
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home')
]

# home -> prikazuje listu recepata
# stranicu kategorije
# stranicu tog izabranog recepta

# Doručak
#
# Glavna jela
#
# Supe i čorbe
#
# Salate
#
# Deserti
#
# Predjela i grickalice
#
# Testenine i rižoto
#
# Brzi obroci (do 30 min)
#
# Vegetarijanska jela
#
# Pića i smutiji