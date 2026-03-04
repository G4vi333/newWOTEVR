from django.shortcuts import render,redirect
from . forms import ProductForm

# Create your views here.
def index(request):
    return render(request,'index.html')
def addproduct(request):
    if request.method == 'POST':
        form=ProductForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
            form=ProductForm()
    return render(request,'addproduct.html',{'form':form})
