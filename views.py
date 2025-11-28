from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .forms import LoginForm, RegisterForm, ProfileForm, DeleteAccountForm
from .models import CustomUser

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Добро пожаловать, {username}!')
                # Редирект на dashboard с правильным URL
                return redirect('dashboard')
            else:
                messages.error(request, 'Неверное имя пользователя или пароль')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = LoginForm()
    return render(request, 'Authapp/login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = RegisterForm()
    return render(request, 'Authapp/register.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, 'Вы успешно вышли из системы')
    return redirect('login')

@login_required
def dashboard_view(request):
    return render(request, 'Authapp/dashboard.html', {'user': request.user})

@login_required
def profile_view(request):
    return render(request, 'Authapp/profile.html', {'user': request.user})

@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно обновлен!')
            return redirect('profile')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = ProfileForm(instance=request.user)
    
    return render(request, 'Authapp/edit_profile.html', {'form': form})

@login_required
def delete_account_view(request):
    if request.method == 'POST':
        form = DeleteAccountForm(request.POST)
        if form.is_valid():
            # Проверяем пароль
            password = form.cleaned_data.get('password')
            user = authenticate(username=request.user.username, password=password)
            
            if user is not None and user == request.user:
                # Сохраняем информацию для логов перед удалением
                username = user.username
                email = user.email
                
                # Выполняем мягкое удаление
                user.soft_delete()
                
                # Выходим из системы
                logout(request)
                
                messages.success(
                    request, 
                    f'Аккаунт {username} был успешно удален. '
                    'Вы можете восстановить его в течение 30 дней, обратившись в поддержку.'
                )
                return redirect('login')
            else:
                messages.error(request, 'Неверный пароль')
        else:
            messages.error(request, 'Пожалуйста, подтвердите удаление аккаунта')
    else:
        form = DeleteAccountForm()
    
    return render(request, 'Authapp/delete_account.html', {'form': form})