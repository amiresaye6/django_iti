from django.shortcuts import render

def contactUs(requist):
    return render(requist, "contactUs/index.html")