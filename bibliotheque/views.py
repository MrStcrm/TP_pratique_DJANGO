from django.db import models
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404

from bibliotheque.models import livre, Emprunt


# Create your views here.
def accueilLivres(request):
    livres = livre.objects.all()
    return render(request, 'indexLivres.html', {'livres': livres})


def addLivres(request):
    if request.method == 'POST':
        titre = request.POST['titre']
        auteur = request.POST['auteur']
        isbn = request.POST['isbn']
        livre.objects.create(titre=titre, auteur=auteur, isbn=isbn)
    return redirect('accueilLivres')

def deleteLivres(request, id):
    livres = get_object_or_404(livre, id=id)
    livres.delete()
    return redirect('accueilLivres')

def modifLivres(request, id):
    livres = get_object_or_404(livre, id=id)
    return render(request, 'updateLivres.html', {'l': livres})

def updateLivres(request):
    if request.method == 'POST':
        livres = get_object_or_404(livre, id=request.POST['id'])
        livres.titre = request.POST['titre']
        livres.auteur = request.POST['auteur']
        livres.isbn = request.POST['isbn']
        livres.save()
    return redirect("accueilLivres")

def accueilEmprunt(request):
    emprunt = Emprunt.objects.all()
    return render(request, 'indexEmprunt.html', {'emprunt': emprunt})

def addEmprunt(request):
    if request.method == 'POST':
        dateEmprunt = request.POST['dateEmprunt']
        dateRetour = request.POST['dateRetour']
        livre = request.POST['livre']
        Emprunt.objects.create(dateEmprunt=dateEmprunt, dateRetour=dateRetour, livre=livre)
    return redirect('accueilEmprunt')

def deleteEmprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    emprunt.delete()
    return redirect('accueilEmprunt')

def modifEmprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    return render(request, 'updateEmprunt.html', {'e': emprunt})

def updateEmprunt(request):
    if request.method == 'POST':
        emprunt = get_object_or_404(Emprunt, id=request.POST['id'])
        emprunt.dateEmprunt = request.POST['dateEmprunt']
        emprunt.dateRetour = request.POST['dateRetour']
        emprunt.save()
    return redirect('accueilEmprunt')