from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.throttling import AnonRateThrottle

from .models import WholesaleApplication
from .serializers import WholesaleApplicationSerializer


class WholesaleApplicationThrottle(AnonRateThrottle):
    scope = "wholesale_application"

    def get_rate(self):
        return "5/hour"


class WholesaleApplicationCreateAPIView(CreateAPIView):
    queryset = WholesaleApplication.objects.all()
    serializer_class = WholesaleApplicationSerializer
    permission_classes = (AllowAny,)
    throttle_classes = (WholesaleApplicationThrottle,)
