from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Product

def index(request):

    products = Product.objects.all().prefetch_related('sizes')
    

    paginator = Paginator(products, 9)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'products': page_obj.object_list,
    }
    return render(request, 'someapp/index.html', context)

def product_detail(request, product_id):

    product = get_object_or_404(Product.objects.prefetch_related('sizes'), id=product_id)
    
    context = {
        'product': product,
    }
    return render(request, 'someapp/product_detail.html', context)
