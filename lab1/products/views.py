from django.shortcuts import render

products = [
    {
        "id": 1,
        "name": "The Classic Crewmate",
        "stock": 10,
        "image": "images/amongus.png",
        "price": 5.00,
        "description": "A suspicious little astronaut looking for tasks to complete."
    },
    {
        "id": 2,
        "name": "King of the Pirates Sticker",
        "stock": 50,
        "image": "images/Monkey D Luffy Sticker.jpeg",
        "price": 3.50,
        "description": "High-quality Monkey D. Luffy sticker. Ready to set sail on your laptop."
    },
    {
        "id": 3,
        "name": "Spaceman Explorer",
        "stock": 2,
        "image": "images/spaceman1.webp",
        "price": 150.00,
        "description": "Professional-grade astronaut gear for your digital desktop."
    },
    {
        "id": 4,
        "name": "Midnight Shawerma",
        "stock": 100,
        "image": "images/shawerma.webp",
        "price": 12.99,
        "description": "The ultimate comfort food. Perfectly wrapped and full of flavor."
    },
    {
        "id": 5,
        "name": "Emergency Red Crewmate",
        "stock": 0,
        "image": "images/redAmongus.png",
        "price": 5.00,
        "description": "He's not the impostor, he's just very focused. Out of stock due to suspicion."
    },
    {
        "id": 6,
        "name": "Abstract Pattern A",
        "stock": 15,
        "image": "images/0b92576f99380984ab812b2212e1a514.jpg",
        "price": 45.00,
        "description": "A unique geometric design perfect for background aesthetics."
    },
    {
        "id": 7,
        "name": "Vibrant Texture B",
        "stock": 8,
        "image": "images/2b22f819a64dc844985e976e2866ffe7.jpg",
        "price": 30.00,
        "description": "High-resolution texture file for modern UI design."
    },
    {
        "id": 8,
        "name": "Super Shawerma Combo",
        "stock": 25,
        "image": "images/shawerma.webp",
        "price": 25.00,
        "description": "A larger serving for the true shawerma enthusiast."
    },
    {
        "id": 9,
        "name": "Deep Space Traveler",
        "stock": 1,
        "image": "images/spaceman1.webp",
        "price": 199.99,
        "description": "Limited edition spaceman render for your collection."
    },
    {
        "id": 10,
        "name": "Gomu Gomu Sticker Pack",
        "stock": 12,
        "image": "images/Monkey D Luffy Sticker.jpeg",
        "price": 10.00,
        "description": "A bundle of three stickers featuring everyone's favorite captain."
    }
]

def products_list(requist):
    return render(requist, 'products/products.html',
                  context={'products': products}
                  )

def product_detail(request, product_id):
    product = next(item for item in products if item["id"] == product_id)
    return render(request, 'products/product_detail.html', {'product': product})