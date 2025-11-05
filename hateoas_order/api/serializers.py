
from rest_framework import serializers
from rest_framework.reverse import reverse
from .models import Order

class OrderHateoasSerializer(serializers.ModelSerializer):
    _links = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['order_id', 'total', 'status', '_links']

    def get__links(self, obj):
        request = self.context['request']
        links = {
            "self": {
                "href": reverse('order-detail', kwargs={'pk': obj.order_id}, request=request),
                "method": "GET"
            },
            "list_all": {
                "href": reverse('order-list', request=request),
                "method": "GET"
            }
        }

        if obj.status == "Pending":
            links["pay"] = {
                "href": reverse('order-pay', kwargs={'pk': obj.order_id}, request=request),
                "method": "POST"
            }
            links["cancel"] = {
                "href": reverse('order-cancel', kwargs={'pk': obj.order_id}, request=request),
                "method": "DELETE"
            }

        elif obj.status == "Paid":
            links["track_shipment"] = {
                "href": reverse('order-track', kwargs={'pk': obj.order_id}, request=request),
                "method": "GET"
            }
            links["refund"] = {
                "href": reverse('order-refund', kwargs={'pk': obj.order_id}, request=request),
                "method": "POST"
            }

        return links