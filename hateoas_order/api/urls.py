

from django.urls import path
from . import views

urlpatterns = [
    path('orders/', views.OrderListView.as_view(), name='order-list'),
    path('orders/<int:pk>/', views.OrderDetailView.as_view(), name='order-detail'),
    
    path('orders/<int:pk>/pay/', views.PayOrderView.as_view(), name='order-pay'),
    path('orders/<int:pk>/cancel/', views.CancelOrderView.as_view(), name='order-cancel'),
    path('orders/<int:pk>/track/', views.TrackOrderView.as_view(), name='order-track'),
    path('orders/<int:pk>/refund/', views.RefundOrderView.as_view(), name='order-refund'),
]