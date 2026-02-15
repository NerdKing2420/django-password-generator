from django.shortcuts import render
import random


# Create your views here.

def home(request):

    return render(request, 'generator/home.html')

def password(request):

    
    characters= list('abcdefghijklmnopqrstuvwxyz')

    if(request.GET.get('uppercase')):
        characters.extend(list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'))
    if(request.GET.get('speical-characters')):
        characters.extend(list('!@#$%^&*()'))
    if(request.GET.get('numbers')):
        characters.extend(list('0123456789'))


    length = int(request.GET.get('length'))
    thePassword = ''

    for x in range(length):
        thePassword += random.choice(characters)

    return render(request,'generator/password.html', {'password' : thePassword})

def about(request):

    return render(request,'generator/about.html')

