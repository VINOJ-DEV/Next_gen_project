from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import UserViewSet, ComponentViewSet, OrderViewSet, StockRequestViewSet, LoginView

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'components', ComponentViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'requests', StockRequestViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/login/', LoginView.as_view()),
    path('api/', include(router.urls)),
]
