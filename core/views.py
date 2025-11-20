from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Sala
from .forms import ReservaForm

def lista_salas(request):
    salas = Sala.objects.filter(disponible=True)
    data = []
    for s in salas:
        reserva = s.esta_ocupada_ahora()
        data.append({'obj': s, 'ocupada': reserva is not None, 'reserva': reserva})
    return render(request, 'core/lista_salas.html', {'salas': data})

def detalle_sala(request, sala_id):
    sala = get_object_or_404(Sala, id=sala_id)
    ocupada = sala.esta_ocupada_ahora()
    form = None

    if not ocupada:
        if request.method == 'POST':
            form = ReservaForm(request.POST)
            if form.is_valid():
                r = form.save(commit=False)
                r.sala = sala
                if sala.esta_ocupada_ahora():
                    messages.error(request, "La sala fue ocupada por otro usuario.")
                else:
                    r.save()
                    messages.success(request, "Reserva exitosa.")
                    return redirect('lista_salas')
        else:
            form = ReservaForm()
    
    return render(request, 'core/detalle_sala.html', {'sala': sala, 'reserva_activa': ocupada, 'form': form})
