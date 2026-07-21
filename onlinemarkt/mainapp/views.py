from django.shortcuts import render, get_object_or_404
from .models import ProductCategory, ProductCard
from django.core.paginator import Paginator

# Create your views here.



def index(request):
    templates = 'mainapp/index.html'
    context = {
        "category": ProductCategory.objects.all()
    }
    return render(request, templates, context)


def detail_category(request, id):

    category = get_object_or_404(ProductCategory, id=id)

    products = ProductCard.objects.filter(product_category_id=id).order_by('-id')
    paginator = Paginator(products, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    templates = 'mainapp/detail_category.html'
    context = {
        'category': category,
        "page_obj": page_obj,
    }
    return render(request, templates, context)