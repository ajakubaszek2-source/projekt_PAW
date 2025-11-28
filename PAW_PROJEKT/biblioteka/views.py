from django.shortcuts import render

# Create your views here.
def osoba_detail(request, pk):
    @api_view(["GET"])
    def osoba_list(request):
     if return.method == "GET":
          return Response
     


from django.http import HttpResponse
import datetime 


def welcome_view(request):
   now = datetime.datetime.now()
   html = f"""
     <html><body>
     Witaj użytkowniku! </br>
        Aktualna data i czas serwera: {now}.
        </body></html>"""
   return HttpResponse(html)

# pominięto inne importy
from .models import Osoba

# pominięto definicję innych widoków

def osoba_list_html(request):
    osoby = Osoba.objects.all()
    return HttpResponse(osoby)

    def __str__(self):
        return f"Osoba : {self.imie} {self.nazwisko}, dodana dnia {self.data_dodania}, o stanowisku {self.stanowisko}, płci {self.plec}.\n" 

# dodajemy brakujący import, chcoiaż w teorii pownien on nadal znajdować sie na górze pliku views.py
from django.shortcuts import render

def osoba_list_html(request):
    # pobieramy wszystkie obiekty Osoba z bazy poprzez QuerySet
    osoby = Osoba.objects.all()

    return render(request,
                  "biblioteka/osoba/list.html",
                  {'osoby': osoby})

def osoba_detail_html(request, id):
    # pobieramy konkretny obiekt Osoba
    osoba = Osoba.objects.get(id=id)

    return render(request,
                  "biblioteka/osoba/detail.html",
                  {'osoba': osoba})
