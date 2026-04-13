from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from projects.models import PoleType
from .models import MaterialEntry
from .forms import MaterialEntryForm


def material_list(request, pole_type_pk):
    pt = get_object_or_404(PoleType, pk=pole_type_pk)
    materials = pt.materials.all()
    form = MaterialEntryForm()
    return render(request, 'materials/list.html', {
        'pt': pt,
        'materials': materials,
        'form': form,
    })


def material_create(request, pole_type_pk):
    pt = get_object_or_404(PoleType, pk=pole_type_pk)
    if request.method == 'POST':
        form = MaterialEntryForm(request.POST)
        if form.is_valid():
            mat = form.save(commit=False)
            mat.pole_type = pt
            mat.save()
            if request.htmx:
                return render(request, 'materials/partials/material_row.html', {'m': mat, 'pt': pt})
            return redirect('material_list', pole_type_pk=pt.pk)
    return redirect('material_list', pole_type_pk=pt.pk)


def material_delete(request, pk):
    mat = get_object_or_404(MaterialEntry, pk=pk)
    pt_pk = mat.pole_type.pk
    if request.method == 'POST':
        mat.delete()
        if request.htmx:
            return HttpResponse('')
        return redirect('material_list', pole_type_pk=pt_pk)
    return None