from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q

from .models import User
from .forms import RegisterForm, LoginForm, EditProfileForm, ChangePasswordForm


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('users:login')
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect('projects:list')
    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('projects:list')


def user_detail_view(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    return render(request, 'users/user-details.html', {'user': user})


@login_required
def edit_profile_view(request):
    form = EditProfileForm(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('users:detail', user_id=request.user.id)
    return render(request, 'users/edit_profile.html', {'form': form})


@login_required
def change_password_view(request):
    form = ChangePasswordForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        update_session_auth_hash(request, request.user)
        return redirect('users:detail', user_id=request.user.id)
    return render(request, 'users/change_password.html', {'form': form})


def participants_view(request):
    users_qs = User.objects.all()
    active_filter = request.GET.get('filter', '')

    if request.user.is_authenticated and active_filter:
        me = request.user
        if active_filter == 'owners-of-favorite-projects':
            # Авторы проектов, добавленных в избранное текущим пользователем
            fav_projects = me.favorites.all()
            users_qs = User.objects.filter(owned_projects__in=fav_projects).distinct()
        elif active_filter == 'owners-of-participating-projects':
            # Авторы проектов, в которых я участвую
            my_projects = me.participating_projects.all()
            users_qs = User.objects.filter(owned_projects__in=my_projects).distinct()
        elif active_filter == 'interested-in-my-projects':
            # Пользователи, которым нравятся мои проекты
            my_projects = me.owned_projects.all()
            users_qs = User.objects.filter(favorites__in=my_projects).distinct().exclude(pk=me.pk)
        elif active_filter == 'participants-of-my-projects':
            # Участники моих проектов
            my_projects = me.owned_projects.all()
            users_qs = User.objects.filter(participating_projects__in=my_projects).distinct().exclude(pk=me.pk)
        else:
            active_filter = ''

    paginator = Paginator(users_qs, 12)
    page = paginator.get_page(request.GET.get('page'))

    return render(request, 'users/participants.html', {
        'participants': page,
        'active_filter': active_filter,
    })
