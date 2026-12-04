from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Agendamento, Conversa, Notificacao
from django.http import Http404
from django.contrib.auth.decorators import login_required
from .forms import AgendamentoForm
from consultas.models import Animal




# Create your views here.
@login_required(login_url='login')
def agendar_visita(request, animal_id):
    animal = Animal.objects.filter(id=animal_id).first()

    if animal is None:
        raise Http404("Animal não encontrado.")

    form = AgendamentoForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            data = form.cleaned_data['data']
            periodo = form.cleaned_data['periodo']
            telefone = form.cleaned_data['telefone']
            mensagem = form.cleaned_data['mensagem']

            if periodo == 'manha':
                horario = '10:00'
            else:
                horario = '15:00'

            try:
                agendamento = Agendamento.objects.create(
                    usuario=request.user,
                    animal=animal,
                    data=data,
                    horario=horario,
                    telefone=telefone,
                    mensagem=mensagem
                )
            except Exception:
                messages.error(
                    request,
                    'Não foi possível realizar o agendamento. Verifique a data e o horário.'
                )
                return render(
                    request,
                    'agendamentos/agendar_visitas.html',
                    {'animal': animal, 'form': form}
                )

            return redirect(
                'agend_completo',
                agendamento_id=agendamento.id
            )

    return render(
        request,
        'agendamentos/agendar_visitas.html',
        {'animal': animal, 'form': form}
    )

@login_required(login_url='login')
def mensagens(request):

    conversas = Conversa.objects.filter(
        usuario=request.user 
    ).select_related('instituicao').prefetch_related('mensagens') 
    #select_related permite obter os dados da ong junto com o da conversa.
    #prefetch_related acessa mensagens relacionadas a uma conversa

    return render(request, 'agendamentos/mensagens.html', {
        'conversas': conversas, #envia as conversas para o templ que apres. cada uma
    })

def agendamentos(request):

    agendamentos = Agendamento.objects.filter(
        usuario=request.user #agendamentos relacionados ao usuário
    ).select_related('animal', 'animal__instituicao').order_by('-id')
#select_related- recurso Django ORM para buscar os dados de objetos numa única consulta, sem várias ao banco.

    return render(
        request,
        'agendamentos/agendamentos.html',
        {'agendamentos': agendamentos}
    )

@login_required
def notificacoes(request):

    notificacoes = Notificacao.objects.filter(usuario=request.user) #Consulta o model Notificacao e as notificações do usuário conectado.

    total = notificacoes.count()
    nao_lidas = notificacoes.filter(lida=False).count()
    lidas = notificacoes.filter(lida=True).count()

    return render(request, 'agendamentos/notificacoes.html', {
        'notificacoes': notificacoes,
        'total': total,
        'nao_lidas': nao_lidas,
        'lidas': lidas,
    }) #Envia as notificações e os resultados para o template

@login_required(login_url='login')
def agend_completo(request, agendamento_id):

    agendamento = Agendamento.objects.filter( #acessa, consulta e verifica se pertence ao user
        id=agendamento_id, #busca o agendamento
        usuario=request.user #verifica se foi feito pelo usuário
    ).select_related('animal', 'animal__instituicao').first() 
    #first retorna o primeiro objeto encontrado ou None, caso nenhum registro corresponda ao dados durante consulta.

    if agendamento is None:
        raise Http404("Agendamento não encontrado!") #caso o usuário tente acessar um agendamento inexistente
    
    if request.method == 'POST':
        if request.POST.get('cancelar_agendamento') == '1': #verifica se o formulário enviado está relacionado ao cancelamento
            if agendamento.situacao != 'cancelado':
                agendamento.situacao = 'cancelado'
                agendamento.save(update_fields=['situacao'])
                messages.success(request, 'Agendamento cancelado com sucesso!')

            return redirect('agendamentos')

    return render(request,'agendamentos/agend_completo.html',{'agendamento': agendamento})