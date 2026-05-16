import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST

from .models import Project
from .forms import ProjectForm


def project_list_view(request):
    projects = Project.objects.select_related('owner').prefetch_related('participants', 'favorited_by')
    paginator = Paginator(projects, 12)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'projects/project_list.html', {'projects': page})


def project_detail_view(request, project_id):
    project = get_object_or_404(
        Project.objects.select_related('owner').prefetch_related('participants'),
        pk=project_id
    )
    return render(request, 'projects/project-details.html', {'project': project})


@login_required
def project_create_view(request):
    form = ProjectForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        project = form.save(commit=False)
        project.owner = request.user
        project.save()
        return redirect('projects:detail', project_id=project.id)
    return render(request, 'projects/create-project.html', {'form': form, 'is_edit': False})


@login_required
def project_edit_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    form = ProjectForm(request.POST or None, instance=project)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('projects:detail', project_id=project.id)
    return render(request, 'projects/create-project.html', {'form': form, 'is_edit': True})


@login_required
@require_POST
def project_complete_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    project.status = 'closed'
    project.save()
    return JsonResponse({'status': 'ok'})


@login_required
@require_POST
def toggle_participate_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    user = request.user
    if user in project.participants.all():
        project.participants.remove(user)
        participating = False
    else:
        project.participants.add(user)
        participating = True
    # JS expects: data.status === 'ok', data.participant (bool)
    return JsonResponse({'status': 'ok', 'participant': participating, 'count': project.participants.count()})


@login_required
@require_POST
def toggle_favorite_view(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    user = request.user
    if user in project.favorited_by.all():
        project.favorited_by.remove(user)
        favorited = False
    else:
        project.favorited_by.add(user)
        favorited = True
    return JsonResponse({'favorited': favorited})


@login_required
def favorites_view(request):
    projects = request.user.favorites.all().order_by('-created_at')
    paginator = Paginator(projects, 12)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'projects/favorite_projects.html', {'projects': page})
