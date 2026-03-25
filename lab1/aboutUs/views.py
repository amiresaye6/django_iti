from django.shortcuts import render

def aboutUs(requist):
    return render(requist, "aboutUs/index.html")