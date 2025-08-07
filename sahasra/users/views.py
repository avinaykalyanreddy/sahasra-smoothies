import json
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.urls import reverse
from users.models import OrderDetails,UserDetails
from .forms import ItemForm

from users.models import  Smoothie
# Create your views here.
from django.contrib import messages

def home(request):

    items  = Smoothie.objects.all()

    context = {"items":items,}

    return render(request,"users/items.html",context=context)

def show_items(request):
    items = Smoothie.objects.all()

    context = {"items": items, }

    return render(request,"users/adminpanel.html",context=context)

def add_smoothie(request):

    form = ItemForm(request.POST or None)



    if form.is_valid():

        form.save()
        messages.success(request,f"New smoothie is added {form.cleaned_data.get("name","_____")}")
        return redirect("users:show_items") #

    return render(request,"users/form.html",{"form":form})


def delete_smoothie(request,id):

    item = Smoothie.objects.get(id=id)

    if item :

        messages.success(request,f"{item.name} is deleted")
        item.delete()

        return redirect("users:show_items") #

    return "Item Not Found" #

def update_smoothie(request,id):

    item = Smoothie.objects.get(id=id)

    form = ItemForm(request.POST or None,instance=item)

    if form.is_valid():

        form.save()
        messages.success(request,f"Smoothies is updated  as {form.cleaned_data.get("name","____")}")
        return redirect("users:show_items")

    return render(request,"users/update.html",{"form":form})

def checkout(request): # coming from js

    if request.method == "POST":
        cart_json = request.POST.get("cart_data")

        cart = (json.loads(cart_json))
        if cart:
            total_price = 0

            for item in cart:

                total = cart[item]["price"] * cart[item]["quantity"]

                cart[item]["total"] = total

                total_price += total

            request.session['cart'] = cart  # Save to session
            request.session['total_price'] = total_price

            return render(request,"users/billing.html",{"cart":cart,"total_price":total_price})

        else:
            return redirect("users:home")

        # return HttpResponse(f"{cart}")
    else:

        return HttpResponse("Invalid request", status=400)

def process_billform(request): # email
    cart = request.session.get('cart')
    total_price = request.session.get('total_price')

    if not cart:
        return HttpResponse("No cart found in session.", status=404)

    user_name = request.POST.get("name")
    user_email = request.POST.get("email")
    address = request.POST.get("address")

    subject = 'Your Order is Confirmed – Sahasra Smoothies 🍓🥭'

    from_email = settings.EMAIL_HOST_USER

    to_email = [user_email]
    text_content = "Thank you for your order with Sahasra Smoothies. Your order has been confirmed."

    html_content = render_to_string("users/orderconform.html",{"cart":cart,"total_price":total_price,"address":address})

    email = EmailMultiAlternatives(subject, text_content,from_email,to_email)
    email.attach_alternative(html_content, "text/html")
    email.send()

    request.session["email"] = user_email
    request.session["user_name"] = user_name

    request.session["address"] = address

    user_detail = UserDetails.objects.create(user_name=user_name,user_email=user_email,user_address=address)

    for _id,items in cart.items():

        order_detail = OrderDetails.objects.create(user=user_detail,smoothie_id=items["id"],smoothie_name=items["name"],smoothie_price=items["price"],
                                                   smoothie_quantity=items["quantity"],smoothie_total=items["total"])

    print(cart)
    print(type(cart))




    return render(request,"users/orderconform.html",{"cart":cart,"total_price":total_price,"address":address,"user_name":user_name})

def total_users_orders(request):



        orders = UserDetails.objects.filter(user_order_complete=False)


        return render(request,"users/total_user_orders.html",{"orders":orders})

def user_items(request,id):

    total_items = OrderDetails.objects.filter(user_id=id,smoothie_order_complete=False)

    total = 0

    for item in total_items:

        total = total + item.smoothie_total


    return render(request,"users/user_items.html",{"total_items":total_items,"total_price":total,"user_id":id})


def order_completed(request,id):

    user_detail = UserDetails.objects.get(id=id)

    user_detail.user_order_complete = True

    user_detail.save()

    order_detail = OrderDetails.objects.filter(user_id=id)

    for item in order_detail:

        item.smoothie_order_complete = True
        item.save()

    messages.success(request,f"{user_detail.user_name} Order Competed")

    return redirect("users:total_users_orders")