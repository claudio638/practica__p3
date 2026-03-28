from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ClienteForm


def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cliente guardado exitosamente.")
            return redirect("crear_cliente")
    else:
        form = ClienteForm()

    return render(request, "clientes/cliente_form.html", {"form": form})
