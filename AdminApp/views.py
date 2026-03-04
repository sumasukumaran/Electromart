from importlib.metadata import files

from django.shortcuts import render,redirect
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from AdminApp.models import CategoryDb,ProductDb
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from WebApp.models import *
from django.contrib import messages
# Create your views here.
def dashboard(request):
    category=CategoryDb.objects.count()
    product=ProductDb.objects.count()
    return render(request,"dashboard.html",{'category':category, 'product':product})
def add_category(request):
    return render(request,"add_category.html")

def save_category(request):
    if request.method=='POST':
        category_name=request.POST.get('category_name')
        description = request.POST.get('description')
        category_img= request.FILES['image']
        obj=CategoryDb(category_name=category_name,description=description,category_img=category_img)
        obj.save()
        messages.success(request,'category saved successfully..!')
        return redirect(add_category)

def display_category(request):
    data=CategoryDb.objects.all()
    return render(request,"display_category.html",{'data':data})

def edit_category(request,cat_id):
    data=CategoryDb.objects.get(id=cat_id)
    return render(request,"edit_category.html",{'data':data})

def update_category(request,cat_id):
    if request.method=='POST':
        category_name=request.POST.get('category_name')
        description = request.POST.get('description')
        try:
            img=request.FILES['image']
            fs=FileSystemStorage()
            file=fs.save(img.name,img)

        except  MultiValueDictKeyError:
            file=CategoryDb.objects.get(id=cat_id).category_img

        CategoryDb.objects.filter(id=cat_id).update(category_name=category_name,description=description,
                                                    category_img=file)
        messages.success(request, 'category details updated..!')
        return redirect(display_category)


def delete_category(request,cat_id):
    data=CategoryDb.objects.filter(id=cat_id)
    data.delete()
    messages.error(request, 'category deleted successfully..!')
    return redirect(display_category)

def add_product(request):
    data=CategoryDb.objects.all()
    return render(request,"add_product.html",{'data':data})

def save_product(request):
    if request.method=='POST':
        category_name=request.POST.get('category')
        product_name = request.POST.get('product')
        price = request.POST.get('price')
        short_des = request.POST.get('short')
        long_des = request.POST.get('long')
        brand = request.POST.get('brand')
        product_img1= request.FILES['picture1']
        product_img2 = request.FILES['picture2']
        product_img3 = request.FILES['picture3']
        obj=ProductDb(categoryName=category_name,product_name=product_name,price=price,short_description=short_des,long_description=long_des,brand=brand,product_img1=product_img1,product_img2=product_img2,product_img3=product_img3)
        obj.save()
        messages.success(request, 'product saved successfully..!')
        return redirect(add_product)

def display_product(request):
    product=ProductDb.objects.all()
    return render(request,"display_product.html",{'product':product})


def edit_product(request,pro_id):
    edit_data=CategoryDb.objects.all()
    product=ProductDb.objects.get(id=pro_id)
    return render(request,"edit_product.html",{'product':product,'edit_data':edit_data})


def update_product(request,pro_id):
    if request.method=='POST':
        category_name=request.POST.get('category')
        product_name = request.POST.get('product')
        price = request.POST.get('price')
        short_des = request.POST.get('short')
        long_des = request.POST.get('long')
        brand = request.POST.get('brand')
        try:
            img=request.FILES['picture1']
            fs=FileSystemStorage()
            file1=fs.save(img.name,img)
        except MultiValueDictKeyError:
            file1=ProductDb.objects.get(id=pro_id).product_img1

        try:
            img = request.FILES['picture2']
            fs = FileSystemStorage()
            file2 = fs.save(img.name, img)
        except MultiValueDictKeyError:
            file2 = ProductDb.objects.get(id=pro_id).product_img2

        try:
            img = request.FILES['picture3']
            fs = FileSystemStorage()
            file3 = fs.save(img.name, img)
        except MultiValueDictKeyError:
            file3 = ProductDb.objects.get(id=pro_id).product_img3

        ProductDb.objects.filter(id=pro_id).update(categoryName=category_name, product_name=product_name, price=price, short_description=short_des,
                        long_description=long_des, brand=brand, product_img1=file1, product_img2=file2,product_img3=file3)
        messages.success(request, 'product details updated..!')
        return redirect(display_product)


def delete_product(request,pro_id):
    product=ProductDb.objects.filter(id=pro_id)
    product.delete()
    messages.error(request, 'product deleted successfully..!')
    return redirect(display_product)



def admin_login_page(request):
    return render(request,"admin_login_page.html")

def admin_login(request):
    if request.method=='POST':
        uname=request.POST.get('username')
        pswd=request.POST.get('password')
        if User.objects.filter(username__contains=uname).exists():
            data=authenticate(username=uname,password=pswd)
            if data is not None:
                login(request,data)
                request.session['username']=uname
                request.session['password']=pswd
                messages.success(request,"Welcome to electromart Admin Dashboard..!")
                return redirect(dashboard)
            else:
                messages.error(request,"invalid password")
                return redirect(admin_login_page)

        else:
            messages.warning(request,"username does not exist..!")
            return redirect(admin_login_page)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)


def contact_details(request):
    contact=ContactDb.objects.all()
    return render(request,"contact_details.html",{'contact':contact})


def delete_contact(request,con_id):
    contact=ContactDb.objects.filter(id=con_id)
    contact.delete()
    return redirect(contact_details)

def order_details(request):
    data =CheckoutDb.objects.all()
    return render(request,"order_details.html",{'data':data})



















