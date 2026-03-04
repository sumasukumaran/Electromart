from django.shortcuts import render, redirect
from AdminApp.models import  *
from WebApp.models import *
import razorpay

# Create your views here.
def home_page(request):
    categories=CategoryDb.objects.all()
    return render(request,"home.html",{'categories':categories})

def about_page(request):
    categories = CategoryDb.objects.all()
    return render(request,"about.html",{'categories':categories})


def contact_page(request):
    categories = CategoryDb.objects.all()
    return render(request,"contact.html",{'categories':categories})


def all_products(request):
    products=ProductDb.objects.all()
    categories = CategoryDb.objects.all()
    latest_products = ProductDb.objects.order_by('-id')[:3]
    return render(request,"all_products.html",{'products':products,'categories':categories,'latest_products':latest_products})


def filtered_products(request,cat_name):
    product=ProductDb.objects.filter(categoryName=cat_name)
    categories = CategoryDb.objects.all()
    return render(request,"filtered_products.html",{'product':product,'categories':categories})

def single_product(request,pro_id):
    categories = CategoryDb.objects.all()
    product=ProductDb.objects.get(id=pro_id)
    return render(request,"single_product.html",{'product':product,'categories':categories})

def sign_in_up(request):
    return render(request,"sign_in_up.html")

def save_registration(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if User_RegistrationDb.objects.filter(Username=username).exists():
            #User already exist..!
             return redirect(sign_in_up)
        elif User_RegistrationDb.objects.filter(Email=email).exists():
        # email id already exist..!
              return redirect(sign_in_up)
        else:
            obj=User_RegistrationDb(Username=username,Email=email,Password=password,Confirm_Password=confirm_password)
            obj.save()
            return redirect(sign_in_up)

def user_login(request):
    if request.method=='POST':
        username=request.POST.get('uname')
        password = request.POST.get('pwd')
        if User_RegistrationDb.objects.filter(Username=username,Password=password).exists():
            request.session['Username']=username
            request.session['Password']=password
            return redirect(home_page)
        else:
            return redirect(sign_in_up)

    else:
        return redirect(sign_in_up)

def user_logout(request):
    del request.session['Username']
    del request.session['Password']
    return redirect(sign_in_up)

def help(request):
    categories = CategoryDb.objects.all()
    return render(request,"help.html",{'categories':categories})

def support(request):
    categories = CategoryDb.objects.all()
    return render(request,"support.html",{'categories':categories})

def save_contact(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email = request.POST.get('email')
        phone= request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        obj=ContactDb(Name=name,Email=email,Phone=phone,Subject=subject,Message=message)
        obj.save()
        return redirect(contact_page)

def cart_page(request):
    categories = CategoryDb.objects.all()
    products = CartDb.objects.filter(Username=request.session['Username'])
    subtotal = 0
    shipping_charge = 0
    total_amount = 0
    for i in products:
        subtotal += i.Total_Price
        if subtotal > 1000000:
            shipping_charge = 0
        elif subtotal > 50000:
            shipping_charge = 100
        else:
            shipping_charge = 250
        total_amount = subtotal + shipping_charge
    return render(request,"cart.html",{'products':products,'categories':categories,'subtotal':subtotal,'shipping_charge':shipping_charge,'total_amount':total_amount})

def checkout_page(request):
    categories = CategoryDb.objects.all()
    products = CartDb.objects.filter(Username=request.session['Username'])
    subtotal = 0
    shipping_charge = 0
    total_amount = 0
    for i in products:
        subtotal += i.Total_Price
        if subtotal > 1000000:
            shipping_charge = 0
        elif subtotal > 50000:
            shipping_charge = 100
        else:
            shipping_charge = 250
        total_amount = subtotal + shipping_charge
    return render(request,"checkout.html",{'products':products,'categories':categories,'subtotal':subtotal,'shipping_charge':shipping_charge,'total_amount':total_amount})


def save_to_cart(request):
    if request.method=="POST":
        username = request.POST.get("username")
        product=request.POST.get("product")
        quantity= request.POST.get("qty")
        price = request.POST.get("price")
        total_price = request.POST.get("total_price")
        obj=CartDb(Username=username,Product=product,Quantity=quantity,Price=price,Total_Price=total_price)
        obj.save()
        return redirect(home_page)

def delete_cart(request,cart_id):
    cart=CartDb.objects.filter(id=cart_id)
    cart.delete()
    return redirect(cart_page)



def save_to_checkout(request):
    if request.method=="POST":
        fullname = request.POST.get("full_name")
        username =request.POST.get("username")
        total_price= request.POST.get("total_price")
        address = request.POST.get("address")
        place = request.POST.get("place")
        message = request.POST.get("message")
        pincode = request.POST.get("pincode")
        mobile = request.POST.get("mobile")
        email = request.POST.get("email")
        obj=CheckoutDb(Fullname=fullname,Username=username,Total_Amount=total_price,Address=address,Place=place,Message=message,Pincode=pincode,Mobile=mobile,Email=email)
        obj.save()
        return redirect(payment)


def payment(request):
    customer = CheckoutDb.objects.order_by('-id').first()
    pay = customer.Total_Amount
    amount = int(pay*100)
    pay_str = str(amount)
    if request.method=="POST":
        order_currency = "INR"
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT','VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({
            'amount':amount,
            'currency':order_currency
        })
    categories = CategoryDb.objects.all()
    return render(request,"payment.html",{'categories':categories,'pay_str':pay_str,'amount':amount})







