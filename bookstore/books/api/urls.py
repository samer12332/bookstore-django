from rest_framework.routers import DefaultRouter
from .views import BookViewSet


app_name = "books_api"

router = DefaultRouter()
router.register("books", BookViewSet, basename="book")

urlpatterns = router.urls
