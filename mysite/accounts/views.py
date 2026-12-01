#import logging

from django.contrib.auth.forms import UserCreationForm
#from django.contrib.auth.signals import user_login_failed
#from django.dispatch import receiver
from django.urls import reverse_lazy
from django.views.generic import CreateView

#logger = logging.getLogger("login_loging")
class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"

#@receiver(user_login_failed)
#def log_failed_login(sender, credentials, request, **kwargs):
#    ip = request.META.get("REMOTE_ADDR") if request else "unknown"
#    logger.warning(f"Failed login attempt from username: {credentials.get("username")}, with ip: {ip}")
