from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect

from .forms import ProjectForm, PoleTypeForm
from .models import Project, PoleType


def project_list(request):
    projects = Project.objects.all()
    form = ProjectForm()
    return render(request, 'projects/list.html', {'projects': projects, 'form': form})


def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save()
            if request.htmx:
                projects = Project.objects.all()
                return render(request, 'projects/partials/project_card.html', {'project': project})
            return redirect('project_detail', pk=project.pk)
    return redirect('project_list')


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    pole_types = project.pole_types.all()
    form = PoleTypeForm()
    return render(request, 'projects/detail.html', {
        'project': project,
        'pole_types': pole_types,
        'form': form,
    })


def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        if request.htmx:
            return HttpResponse('')
        return redirect('project_list')
    return None


def pole_type_create(request, project_pk):
    project = get_object_or_404(Project, pk=project_pk)
    if request.method == 'POST':
        form = PoleTypeForm(request.POST)
        if form.is_valid():
            pole_type = form.save(commit=False)
            pole_type.project = project
            pole_type.save()
            if request.htmx:
                return render(request, 'projects/partials/pole_row.html', {'pt': pole_type, 'project': project})
            return redirect('project_detail', pk=project.pk)
    return redirect('project_detail', pk=project.pk)


def pole_type_update(request, pk):
    pt = get_object_or_404(PoleType, pk=pk)
    if request.method == 'POST':
        form = PoleTypeForm(request.POST, instance=pt)
        if form.is_valid():
            pt = form.save()
            if request.htmx:
                return render(request, 'projects/partials/pole_row.html', {'pt': pt, 'project': pt.project})
    return redirect('project_detail', pk=pt.project.pk)


def pole_type_delete(request, pk):
    pt = get_object_or_404(PoleType, pk=pk)
    project_pk = pt.project.pk
    if request.method == 'POST':
        pt.delete()
        if request.htmx:
            return HttpResponse('')
        return redirect('project_detail', pk=project_pk)
    return None
