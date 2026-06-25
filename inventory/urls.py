from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard),

    path('products/', views.product_list),
    path('add-product/', views.add_product),

    path('categories/', views.category_list),
    path('add-category/', views.add_category),
    path('edit-product/<int:id>/', views.edit_product),
    path('delete-product/<int:id>/', views.delete_product),

    path('edit-category/<int:id>/', views.edit_category),
    path('delete-category/<int:id>/', views.delete_category),

     path('increase-stock/<int:id>/', views.increase_stock),
     path('decrease-stock/<int:id>/', views.decrease_stock),
    path('low-stock/', views.low_stock_items),
]