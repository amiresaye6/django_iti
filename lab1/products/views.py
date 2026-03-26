from django.shortcuts import render, get_object_or_404, redirect
from products.models import Product
from categories.models import Category

def get_products():
    """Fetch all products from database"""
    return Product.objects.all()

def products_list(request):
    """Render products list page"""
    products = get_products()
    return render(request, 'products/products.html',
                  context={'products': products}
                  )

def product_detail(request, product_id):
    """Render product details page"""
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'products/product_detail.html', {'product': product})

def create_product(request):
    """Create a new product"""
    categories = Category.objects.all()
    
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        description = request.POST.get("description", "").strip()
        price = request.POST.get("price", "").strip()
        stock = request.POST.get("stock", "").strip()
        image = request.FILES.get("image")
        category_id = request.POST.get("category")
        
        category = Category.objects.filter(pk=category_id).first() if category_id else None
        
        product = Product(
            name=name,
            description=description,
            price=float(price) if price else 0,
            stock=int(stock) if stock else 0,
            image=image,
            category=category
        )
        product.save()
        return redirect('productDetails', product_id=product.id)
    
    return render(request, 'products/create.html',
                  context={'categories': categories})

def edit_product(request, product_id):
    """Edit an existing product"""
    product = get_object_or_404(Product, id=product_id)
    categories = Category.objects.all()
    
    if request.method == "POST":
        product.name = request.POST.get("name", "").strip()
        product.description = request.POST.get("description", "").strip()
        product.price = float(request.POST.get("price", product.price))
        product.stock = int(request.POST.get("stock", product.stock))
        
        if request.FILES.get("image"):
            product.image = request.FILES.get("image")
        
        category_id = request.POST.get("category")
        product.category = Category.objects.filter(pk=category_id).first() if category_id else None
        
        product.save()
        return redirect('productDetails', product_id=product.id)
    
    return render(request, 'products/edit.html',
                  context={'product': product, 'categories': categories})

def delete_product(request, product_id):
    """Delete a product"""
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect('productsList')