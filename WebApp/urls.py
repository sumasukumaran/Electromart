from django.urls import path
from WebApp import views

urlpatterns=[

          path('',views.home_page,name="home_page"),
          path('about_page/',views.about_page,name="about_page"),
          path('contact_page/',views.contact_page,name="contact_page"),
          path('all_products/', views.all_products, name="all_products"),
          path('filtered_products/<cat_name>/', views.filtered_products, name="filtered_products"),
          path('single_product/<int:pro_id>/', views.single_product, name="single_product"),
          path('sign_in_up/', views.sign_in_up, name="sign_in_up"),
          path('save_registration/', views.save_registration, name="save_registration"),
          path('user_login/', views.user_login, name="user_login"),
          path('user_logout/', views.user_logout, name="user_logout"),
          path('help/', views.help, name="help"),
          path('support/', views.support, name="support"),
          path('save_contact/', views.save_contact, name="save_contact"),
         path('cart_page/', views.cart_page, name="cart_page"),
         path('checkout_page/', views.checkout_page, name="checkout_page"),
         path('save_to_cart/', views.save_to_cart, name="save_to_cart"),
         path('save_to_checkout/', views.save_to_checkout, name="save_to_checkout"),
         path('payment/', views.payment, name="payment"),
        path('delete_cart/<int:cart_id>/', views.delete_cart, name="delete_cart"),






    ]
