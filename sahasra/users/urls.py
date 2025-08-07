
from users import views
from django.urls import  path

app_name = "users"

urlpatterns = [

    path("home/",views.home,name="home"),
    path("admin-show-items/",views.show_items,name="show_items"),

    path("add_smoothie/",views.add_smoothie,name="add_smoothie"),

    path("delete_smoothie/<int:id>",views.delete_smoothie,name="delete_smoothie"),

    path("update_smoothie/<int:id>",views.update_smoothie,name="update_smoothie"),

    path("checkout/",views.checkout,name="checkout"),

    path("proccess_billform/",views.process_billform,name="process_billform"),

    path("total_users_orders/",views.total_users_orders,name="total_users_orders"),

    path("user_items/<int:id>",views.user_items,name="user_items"),

    path("order_completed/<int:id>",views.order_completed,name="order_completed"),


]