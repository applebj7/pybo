from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Count, F
from django.shortcuts import render, redirect
from common.forms import UserForm
from pybo.models import Category, Question


def logout_view(request):
    logout(request)

    return redirect('index')

def signup(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)

            return redirect('index')
    else:
        form = UserForm()
    return render(request, 'common/signup.html', {'form':form})

def admin(request):
    user_list       = User.objects.all().order_by('id')
    category_list   = Category.objects.all()

    # 페이징(USER)
    page = request.GET.get('page', '1')  # 페이지
    user_paginator = Paginator(user_list, 5)  # 페이지당 보여줄 목록갯수 설정
    user_page_obj = user_paginator.get_page(page)

    # 페이징(CATEGORY)
    page = request.GET.get('page', '1')  # 페이지
    category_paginator = Paginator(category_list, 5)  # 페이지당 보여줄 목록갯수 설정
    category_page_obj = category_paginator.get_page(page)

    # for test in popular_list:
    #     print(f"test = {test} | popular_list |")

    context = {'user_list':user_page_obj, 'category_list':category_page_obj}

    return render(request, 'common/admin.html', context)

def info(request):

    return render(request, 'common/info.html')
