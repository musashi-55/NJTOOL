"""
URL configuration for utiltools project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from njtool import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'), # 何も入力しない時はホーム画面へ
    path('add-customer/', views.add_customer, name='add_customer'),
    path('consult/<int:customer_id>/', views.consult_detail, name='consult_detail'),
    path('delete/<int:customer_id>/', views.delete_customer, name='delete_customer'),
    path('quiz/', views.quiz_view, name='quiz_view'),
    path('search-dict/', views.search_dict, name='search_dict'),
    path('login/', auth_views.LoginView.as_view(template_name='njtool/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
