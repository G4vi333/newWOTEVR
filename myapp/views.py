from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.shortcuts import render,redirect
from django.views.decorators.csrf import csrf_exempt
from django_daraja.mpesa.core import MpesaClient

from.forms import ProductForm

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

def home(request):
    return render(request,'pay.html')

def lipa_na_mpesa_online(request):
    if request.method == 'POST':
        phone_number = request.POST.get('phone')
        amount=int(request.POST[('amount')])
        account_reference='chrome'
        transaction_desc='payment of school fees'
        callback_url= 'https://gooselike-bryleigh-despondingly.ngrok-free.dev/callback'
        cl=MpesaClient()
        response=cl.stk_push(phone_number,amount,account_reference,transaction_desc,callback_url)
        return HttpResponse("PAYMENT SUCCESSFULL", response)
    return HttpResponse("invalid request")

@csrf_exempt
def callback(request):
    if request.method == 'POST':
        data=request.POST
        print("callback data", data)
        return JsonResponse({'status':"success"})
    return JsonResponse({'status':"invalid request"})


