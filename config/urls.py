from django.contrib import admin
from django.urls import include, path
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', IndexView.as_view(), name='index'), 
    path('instituicoes/', InstituicoesView.as_view(), name='instituicoes'),
    path('cursos/', CursosView.as_view(), name='cursos'),
    path('disciplinas/', DisciplinasView.as_view(), name='disciplinas'),
    path('estudantes/', EstudantesView.as_view(), name='estudantes'),
    path('professores/', ProfessoresView.as_view(), name='professores'),
    path('cidades/', CidadesView.as_view(), name='cidades'),
    path('ocupacoes/', OcupacoesView.as_view(), name='ocupacoes'),
    path('areas_saber/', AreasSaberView.as_view(), name='areas_saber'),
    path('turmas/', TurmasView.as_view(), name='turmas'),
    path('matriculas/', MatriculasView.as_view(), name='matriculas'),
    path('avaliacoes/', AvaliacoesView.as_view(), name='avaliacoes'),
    path('frequencias/', FrequenciasView.as_view(), name='frequencias'),
    path('ocorrencias/', OcorrenciasView.as_view(), name='ocorrencias'),
    path('tipos_avaliacao/', TiposAvaliacaoView.as_view(), name='tipos_avaliacao'),
    path('turnos/', TurnosView.as_view(), name='turnos'),
]
