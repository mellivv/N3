from django.urls import path
from . import views


app_name = 'livros'

urlpatterns =[
    path('', views.livro_lista, name = 'livro_lista'),
    path('livro/novo/', views.livro_criar, name='livro_criar'),
    path('livro/<int:pk>/', views.livro_detalhe, name='livro_detalhe'),
    path('livro/<int:pk>/editar/', views.livro_editar, name='livro_editar'),
    path('livro/<int:pk>/excluir/', views.livro_excluir, name='livro_excluir')
]