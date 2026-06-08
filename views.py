import logging
import base64
import sys
import datetime, json
from datetime import datetime, timedelta , time
from json import JSONEncoder
import json
from decimal import Decimal
from django.utils.dateparse import parse_date

from decimal import Decimal
from django.db.models import Sum
from django.shortcuts import render , redirect
from django.views import View
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.models import Group
from django.template import Context, Template
from django.utils.decorators import method_decorator
from django.forms.models import model_to_dict
from django.contrib import messages
from django.core.paginator import EmptyPage, InvalidPage, Paginator
from django.views.generic import View
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils.translation import get_language
from django.contrib.auth.models import User


from django.shortcuts import render
from django.conf import settings
from django.core.files.storage import FileSystemStorage

from lc_church.encoders import DefaultEncoder


class UserLogin(View):
    template_name = 'login.html'

    def get(self , request):     
        return render(request , self.template_name)

    def post(self , request):
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, "Logged In Successfully")                
                return redirect('home')
            else:
                messages.error(request, "Incorrect Username (Or) Password")
        else:
            messages.error(request, "Invalid Username (Or) Password")

        return render(request , self.template_name)




class UserLogout(View):
    def get(self , request):
        logout(request)
        messages.success(request, "Logged Out Successfully")
        return redirect('login') 





class HomeView(View):
    template_name = "index.html"

    def get(self , request): 
        return render(request , self.template_name)


    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

