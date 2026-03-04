from django.urls import path
from . import views

app_name = "njtool"
urlpatterns = [
    path("", views.index, name="index"), #トップページのため第一引数は空文字。
]