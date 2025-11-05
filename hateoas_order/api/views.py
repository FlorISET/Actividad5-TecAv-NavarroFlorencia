from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Order
from .serializers import OrderHateoasSerializer

class OrderListView(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderHateoasSerializer

class OrderDetailView(generics.RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderHateoasSerializer

class PayOrderView(APIView):
    def post(self, request, pk):
        return Response({"message": f"Order {pk} paid successfully"})

class CancelOrderView(APIView):
    def delete(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
            order.status = "Cancelled"
            order.save()
            return Response({"message": f"Order {pk} cancelled"})
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=404)

class TrackOrderView(APIView):
    def get(self, request, pk):
        return Response({"tracking": f"Package for order {pk} is in transit"})

class RefundOrderView(APIView):
    def post(self, request, pk):
        return Response({"message": f"Refund for order {pk} processed"})