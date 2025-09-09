from django.urls import path
from .  import views

# URLConf
urlpatterns = [
    path('hello/', views.say_hello) # Não é necessário playground/hello/ pois na Url principal o prefixo já existe
]
