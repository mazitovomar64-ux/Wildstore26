from django.urls import path,include
from rest_framework import routers




from .views import (UserProfileViewSet,CategoryListAPIView, CategoryDetailAPIView ,SubCategoryListAPIView,SubCategoryDetailAPIView,
                   ProductListAPIView,ProductDetailAPIView,ProductImageViewSet,ReviewViewSet,CartViewSet,
                   CartItemViewSet,RegisterView,LoginView,LogoutView)

router = routers.DefaultRouter()

router.register(r'user/', UserProfileViewSet, basename='user'),
router.register(r'product_image/', ProductImageViewSet, basename='product_image'),
router.register(r'review/', ReviewViewSet, basename='review'),




urlpatterns = [
    path('',include(router.urls)),

    path('register',RegisterView.as_view()),
    path('login',LoginView.as_view()),
    path('logout',LogoutView.as_view()),
    path('category/',CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('product/',ProductListAPIView.as_view(),name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(),name='product_list'),
    path('cart/', CartViewSet.as_view(),name='cart_detail'),
    path('cart_item/', CartItemViewSet.as_view()),
    path('cart_item/<int:pk>',CartItemViewSet.as_view())
]