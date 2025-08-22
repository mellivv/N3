from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro
from .forms import LivroForm
from django.http import HttpResponse


def livro_lista(request):
    livros = Livro.objects.all().order_by('nome')
    return render(request,'livros/livro_lista.html', {'livros': livros})

def livro_criar(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('livros:livro_lista')
    else:
        form = LivroForm()
        return render(request, 'livros/livro_form.html', {'form': form, 'titulo_pagina': 'Adicionar Livro'})

def livro_detalhe(request, pk):
    livro = get_object_or_404(Livro, pk=pk)

    return render(request, 'livros/livro_detalhe.html', {'livro' : livro})

def livro_editar(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return redirect('livros:livro_detalhe', pk=livro.pk)

    else:
        form = LivroForm(instance=livro)

    return render( request, 'livros/livro_form.html',
                   {'form' : form, 'livro' : livro, 'titulo_pagina' : 'Editar'})

def livro_excluir(request, pk):
    livro = get_object_or_404(Livro, pk=pk)

    if request.method == 'POST':
        livro.delete()
        return redirect('livros:livro_lista')
    return render(request,'livros/livro_confirma_exclusao.html',{'livro' : livro})
