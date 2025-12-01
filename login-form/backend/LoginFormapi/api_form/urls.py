from django.urls import path
from api_form.views import UserRegistrationView
from api_form.views import UserLoginView
from api_form.views import UserProfileView
from api_form.views import UserChangePasswordView
urlpatterns = [
   
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('changepassword/', UserChangePasswordView.as_view(), name='changepassword'),

]