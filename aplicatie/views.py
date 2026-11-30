from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
    return HttpResponse("Primul raspuns")

contor_id = 0
suma = 0

def aduna_numere(request,slug):
    global contor_id, suma
    sir_char = slug
    nb_list = []
    for char in reversed(sir_char):
        if char.isdigit():
            nb_list.append(char)
        else:
            break
    if nb_list:
        valoare = int("".join(reversed(nb_list)))
        suma += valoare
    else:
        return HttpResponse("-eroare")
    contor_id += 1
        
    return HttpResponse(f"numar cereri:{contor_id} suma numere:{suma}")

def afiseaza_liste(request):
    valori_liste = dict(request.GET.lists())

    return render(request, "baza_task_extra.html", {
            "valori_liste": valori_liste
        }
    )
contor_nume = 0
def numara_nume(request,nume_complet):
    global contor_nume
    contor_nume += 1
    #print(nume_complet)
    return HttpResponse(f"{contor_nume}")

def cauta_subsir(request,subsir):
    lungime = len(subsir)
    return HttpResponse(f"Subșirul găsit este '{subsir}' și are lungimea: {lungime}")

d={
    "lista":[
        {
            "a":10,
            "b":20,
            "operatie":"suma"
        },
        {
            "a":40,
            "b":20,
            "operatie":"diferenta"
        },
        {
            "a":25,
            "b":30,
            "operatie":"suma"
        },
        {
            "a":40,
            "b":30,
            "operatie":"diferenta"
        },
        {
            "a":100,
            "b":50,
            "operatie":"diferenta"
        }
    ]
}
def parse_d(request):
    global d
    valoare_operatie = 0
    operator_a = 0
    operator_b = 0
    semn_ecuatie=''
    lista_html = []
    dict_lista = d['lista']
    for elem in dict_lista:
        for k,v in elem.items():
            if k == 'a':
                operator_a = v
            elif k == 'b':
                operator_b = v
                
            if k == 'operatie':
                if v == 'suma':
                    valoare_operatie = operator_a + operator_b
                    semn_ecuatie = "+"
                elif v == 'diferenta':
                    valoare_operatie = operator_a - operator_b
                    semn_ecuatie = "-"
        lista_html.append(f'{operator_a}{semn_ecuatie}{operator_b}={valoare_operatie}')
    # if lista_html:
    #     for elem in lista_html:
    #         print (elem)
            
    return render(request, "render_d.html", {
                "lista_html": lista_html
            }
        )