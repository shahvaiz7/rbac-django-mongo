from django.shortcuts import render, redirect, get_object_or_404
from .models import ClimateRecord
from .forms import ClimateRecordForm

# READ (List all records)
def record_list(request):
    records = ClimateRecord.objects.all()
    return render(request, 'climate/record_list.html', {'records': records})

# CREATE (Add new record)
def record_create(request):
    if request.method == "POST":
        form = ClimateRecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ClimateRecordForm()
    return render(request, 'climate/record_form.html', {'form': form})

def record_update(request, pk):
    if not pk or pk == "None":
        return redirect('dashboard')  # prevent error
    record = get_object_or_404(ClimateRecord, pk=pk)
    if request.method == "POST":
        form = ClimateRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ClimateRecordForm(instance=record)
    return render(request, 'climate/record_form.html', {'form': form, 'record': record})


def record_delete(request, pk):
    if not pk or pk == "None":
        return redirect('dashboard')  # prevent error
    record = get_object_or_404(ClimateRecord, pk=pk)
    if request.method == "POST":
        record.delete()
        return redirect('dashboard')
    return render(request, 'climate/record_confirm_delete.html', {'record': record})
