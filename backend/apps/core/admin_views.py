from django.db.models import F, Sum
from django.utils import timezone
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.inventory.models import InventoryBalance
from apps.orders.models import Order
from apps.wholesale.models import WholesaleApplication


ORDER_STATUS_FA = {
    Order.Status.PENDING_PAYMENT: "در انتظار پرداخت",
    Order.Status.PAID: "پرداخت‌شده",
    Order.Status.PROCESSING: "در حال آماده‌سازی",
    Order.Status.SHIPPED: "ارسال‌شده",
    Order.Status.DELIVERED: "تحویل‌شده",
    Order.Status.CANCELLED: "لغوشده",
    Order.Status.EXPIRED: "منقضی‌شده",
}


class AdminDashboardAPIView(APIView):
    permission_classes = (IsAdminUser,)

    def get(self, request):
        today = timezone.localdate()
        paid_statuses = (Order.Status.PAID, Order.Status.PROCESSING, Order.Status.SHIPPED, Order.Status.DELIVERED)
        revenue = Order.objects.filter(status__in=paid_statuses).aggregate(total=Sum("total_rial"))["total"] or 0
        low_stock = (
            InventoryBalance.objects.select_related("variant__product")
            .annotate(available_count=F("on_hand") - F("reserved"))
            .filter(available_count__lte=5)
            .order_by("available_count", "variant__product__name")[:8]
        )
        orders = Order.objects.select_related("user").prefetch_related("items").order_by("-created_at")[:8]
        applications = WholesaleApplication.objects.order_by("-created_at")[:6]
        return Response({
            "metrics": {
                "orders_today": Order.objects.filter(created_at__date=today).count(),
                "awaiting_payment": Order.objects.filter(status=Order.Status.PENDING_PAYMENT).count(),
                "low_stock_count": InventoryBalance.objects.annotate(available_count=F("on_hand") - F("reserved")).filter(available_count__lte=5).count(),
                "new_wholesale_applications": WholesaleApplication.objects.filter(status=WholesaleApplication.Status.NEW).count(),
                "revenue_rial": revenue,
            },
            "orders": [{
                "id": str(order.public_id),
                "customer": order.recipient_name,
                "mobile": order.phone_number,
                "created_at": order.created_at,
                "item_count": sum(item.quantity for item in order.items.all()),
                "total_rial": order.total_rial,
                "status": order.status,
                "status_label": ORDER_STATUS_FA.get(order.status, order.status),
            } for order in orders],
            "low_stock": [{
                "sku": item.variant.sku,
                "product": item.variant.product.name,
                "available": item.available_count,
            } for item in low_stock],
            "wholesale_applications": [{
                "id": application.id,
                "name": application.name,
                "mobile": application.mobile,
                "city": application.city,
                "status": application.status,
                "created_at": application.created_at,
            } for application in applications],
        })
