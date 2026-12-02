from django.shortcuts import render
from django.views.generic import TemplateView , ListView
from.models import Category , Product
# Create your views here.



# def home(request):
#     categorys = Category.objects.filter(parent__isnull=True)
#     subcategories = Category.objects.filter(parent__isnull=False)
#     products = Product.objects.all()
#     context = {
#         'categorys':categorys,
#         'products': products,
#         'subcategories':subcategories
#     }
#     return render(request , "catalog/home.html" , context)


class Homeviews(TemplateView):
    template_name = "catalog/home.html"
    #context_objects_name = 'products'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get("search")
        products = Product.objects.all()
        if query:
            products = products.filter(name__icontains =query)

        context['categorys'] = Category.objects.filter(parent__isnull=True)
        context['subcategories']= Category.objects.filter(parent__isnull=False)
        #context['products'] = Product.objects.all()
        context['products'] = products
        return context
    


class Categorypage(ListView):
    model = Product
    template_name= "catalog/categoryPage.html" 
    context_object_name = "products"

    def get_queryset(self):
        
        category_id = self.kwargs.get('pk')
        query = self.request.GET.get('search')
        product = Product.objects.all()
        if category_id:

           product = product.filter(category_id=category_id)

        if query:
            product = product.filter(name__icontains = query)

        return product
    def get_context_data(self, **kwargs):
        
        context = super().get_context_data(**kwargs)
        
        context['categorys'] = Category.objects.filter(parent__isnull=True)
        context['subcategories']= Category.objects.filter(parent__isnull=False)
        
        return context











class Productlist(ListView):
    template_name = "productlist"    