from django.shortcuts import render, redirect
from .models import Product, Category
from django.shortcuts import get_object_or_404

# Dashboard
def dashboard(request):
    total_products = Product.objects.count()
    total_categories = Category.objects.count()

    return render(request, 'inventory/dashboard.html', {
        'total_products': total_products,
        'total_categories': total_categories
    })


# Product list
def product_list(request):
    products = Product.objects.all()

    return render(request, 'inventory/product_list.html', {
        'products': products
    })


# Category list
def category_list(request):
    categories = Category.objects.all()

    return render(request, 'inventory/category_list.html', {
        'categories': categories
    })


# Add category
def add_category(request):
    if request.method == "POST":
        name = request.POST['name']
        description = request.POST['description']

        Category.objects.create(
            name=name,
            description=description
        )
        return redirect('/categories/')

    return render(request, 'inventory/add_category.html')


# Add product
def add_product(request):
    categories = Category.objects.all()

    if request.method == "POST":
        name = request.POST['name']
        sku = request.POST['sku']
        price = request.POST['price']
        stock = request.POST['stock_quantity']
        category_id = request.POST['category']

        category = Category.objects.get(id=category_id)

        Product.objects.create(
            name=name,
            sku=sku,
            price=price,
            stock_quantity=stock,
            category=category
        )
        return redirect('/products/')

    return render(request, 'inventory/add_product.html', {
        'categories': categories
    })

# Edit Product list
def edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    categories = Category.objects.all()

    if request.method == "POST":
        product.name = request.POST['name']
        product.sku = request.POST['sku']
        product.price = request.POST['price']
        product.stock_quantity = request.POST['stock_quantity']
        product.category = Category.objects.get(
            id=request.POST['category']
        )

        product.save()

        return redirect('/products/')

    return render(request, 'inventory/edit_product.html', {
        'product': product,
        'categories': categories
    })

# Delete Product

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()

    return redirect('/products/')

#Edit Category


def edit_category(request, id):
    category = get_object_or_404(Category, id=id)

    if request.method == "POST":
        category.name = request.POST['name']
        category.description = request.POST['description']

        category.save()

        return redirect('/categories/')

    return render(request, 'inventory/edit_category.html', {
        'category': category
    })

#Delete category


def delete_category(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()

    return redirect('/categories/')


# Increase the stock Quantity

def increase_stock(request, id):
    product = get_object_or_404(Product, id=id)

    product.stock_quantity += 1
    product.save()

    return redirect('/products/')

# Decrease the stock Quantity

def decrease_stock(request, id):
    product = get_object_or_404(Product, id=id)

    if product.stock_quantity > 0:
        product.stock_quantity -= 1
        product.save()

    return redirect('/products/')



def low_stock_items(request):
    products = Product.objects.filter(stock_quantity__lt=5)

    return render(request, 'inventory/low_stock.html', {
        'products': products
    })