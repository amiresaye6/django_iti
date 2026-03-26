from django.shortcuts import render, get_object_or_404, redirect
from categories.models import Category

# Create your views here.

def categories_landing(request):
    """Display all categories"""
    categories = Category.objects.all()
    return render(request, 'categories/categories.html', 
                  context={'categories': categories})

def category_show(request, category_id):
    """Display single category and all its products"""
    category = get_object_or_404(Category, id=category_id)
    products = category.products.all()
    return render(request, 'categories/show.html', 
                  context={'category': category, 'products': products})

def create_category(request):
    """Create a new category"""
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        logo = request.FILES.get("logo")
        
        category = Category(
            name=name,
            logo=logo
        )
        category.save()
        return redirect('categoryShow', category_id=category.id)
    
    return render(request, 'categories/create.html')

def edit_category(request, category_id):
    """Edit an existing category"""
    category = get_object_or_404(Category, id=category_id)
    
    if request.method == "POST":
        category.name = request.POST.get("name", "").strip()
        
        if request.FILES.get("logo"):
            category.logo = request.FILES.get("logo")
        
        category.save()
        return redirect('categoryShow', category_id=category.id)
    
    return render(request, 'categories/edit.html',
                  context={'category': category})

def delete_category(request, category_id):
    """Delete a category"""
    category = get_object_or_404(Category, id=category_id)
    category.delete()
    return redirect('categoriesLanding')