from django.contrib import admin
from .models import *

class DisciplinaCursoInline(admin.TabularInline):
    model = DisciplinaCurso
    extra = 1

class PessoaInline(admin.TabularInline):
    model = Estudante
    extra = 1

class CursoInline(admin.TabularInline):
    model = Curso
    extra = 1
    fields = ('nome', 'area_saber', 'carga_horaria_total')

class MatriculaInline(admin.TabularInline):
    model = Matricula
    extra = 1

class AvaliacaoInline(admin.TabularInline):
    model = Avaliacao
    extra = 1

class CidadeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'uf')
    search_fields = ('nome', 'uf')

# RF02
class OcupacaoAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [PessoaInline] 

# RF03
class InstituicaoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cidade', 'email', 'telefone')
    search_fields = ('nome', 'cidade__nome')
    inlines = [CursoInline]

# RF04
class AreaSaberAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [CursoInline]

# RF07
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'area_saber')
    search_fields = ('nome',)
    inlines = [AvaliacaoInline]

# RF11
class TurmaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'curso', 'turno')
    search_fields = ('nome',)
    inlines = [MatriculaInline]

admin.site.register(Cidade, CidadeAdmin) 
admin.site.register(Ocupacao, OcupacaoAdmin) 
admin.site.register(Instituicao, InstituicaoAdmin)
admin.site.register(AreaSaber, AreaSaberAdmin)
admin.site.register(Disciplina, DisciplinaAdmin)
admin.site.register(Turma, TurmaAdmin)

admin.site.register(Turno)
admin.site.register(TipoAvaliacao)
admin.site.register(Estudante)
admin.site.register(Professor)
admin.site.register(Curso) 
admin.site.register(DisciplinaCurso)
admin.site.register(Matricula)
admin.site.register(Avaliacao)
admin.site.register(Frequencia)
admin.site.register(Ocorrencia)