from django.shortcuts import render
import requests

# Create your views here.
def index(request):
    response=requests.get("https://jsonplaceholder.typicode.com/users")
    user=response.json()
    # print(user)
    return render(request,'index.html',{'user':user})
def countries(request):
    response = requests.get('https://restcountries.com/v3.1/all')
    countries = response.json()
    print(countries)
    return render(request, 'countries.html', {'countries': countries})

def currency(request):
    pass