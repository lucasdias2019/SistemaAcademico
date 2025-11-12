from django.db import models

# RF12
class Cidade(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Cidade")
    uf = models.CharField(max_length=2, verbose_name="UF") 

    class Meta:
        verbose_name = "Cidade"
        verbose_name_plural = "Cidades"

    def __str__(self):
        return f"{self.nome} - {self.uf}"

# RF02
class Ocupacao(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Ocupação")

    class Meta:
        verbose_name = "Ocupação"
        verbose_name_plural = "Ocupações"

    def __str__(self):
        return self.nome

# RF04
class AreaSaber(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Área do Saber")

    class Meta:
        verbose_name = "Área do Saber"
        verbose_name_plural = "Áreas do Saber"

    def __str__(self):
        return self.nome

# RF06
class Turno(models.Model):
    nome = models.CharField(max_length=50, verbose_name="Turno")

    class Meta:
        verbose_name = "Turno"
        verbose_name_plural = "Turnos"

    def __str__(self):
        return self.nome

# RF15
class TipoAvaliacao(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Tipo de Avaliação")

    class Meta:
        verbose_name = "Tipo de Avaliação"
        verbose_name_plural = "Tipos de Avaliação"

    def __str__(self):
        return self.nome

# RF03
class Instituicao(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    site = models.CharField(max_length=100, verbose_name="Site")
    email = models.EmailField(verbose_name="Email")
    telefone = models.CharField(max_length=20, verbose_name="Telefone")
    cidade = models.ForeignKey(Cidade, on_delete=models.PROTECT, verbose_name="Cidade")

    class Meta:
        verbose_name = "Instituição de Ensino"
        verbose_name_plural = "Instituições de Ensino"

    def __str__(self):
        return self.nome

# RF01
class Pessoa(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    nome_do_pai = models.CharField(max_length=100, verbose_name="Nome do Pai")
    nome_da_mae = models.CharField(max_length=100, verbose_name="Nome da Mãe")
    cpf = models.CharField(max_length=11, unique=True, verbose_name="CPF")
    data_nasc = models.DateField(verbose_name="Data de Nascimento")
    email = models.EmailField(verbose_name="Email")
    cidade = models.ForeignKey(Cidade, on_delete=models.PROTECT, verbose_name="Cidade")
    ocupacao = models.ForeignKey(Ocupacao, on_delete=models.PROTECT, verbose_name="Ocupação")

    class Meta:
        verbose_name = "Pessoa"
        verbose_name_plural = "Pessoas"

    def __str__(self):
        return self.nome

# RF01 
class Estudante(Pessoa):
    class Meta:
        verbose_name = "Estudante"
        verbose_name_plural = "Estudantes"

class Professor(Pessoa):
    class Meta:
        verbose_name = "Professor"
        verbose_name_plural = "Professores"

# RF05
class Curso(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    carga_horaria_total = models.IntegerField(verbose_name="Carga Horária Total (horas)")
    duracao_meses = models.IntegerField(verbose_name="Duração (meses)")
    area_saber = models.ForeignKey(AreaSaber, on_delete=models.PROTECT, verbose_name="Área do Saber")
    instituicao = models.ForeignKey(Instituicao, on_delete=models.CASCADE, verbose_name="Instituição")

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

    def __str__(self):
        return self.nome

# RF07
class Disciplina(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    area_saber = models.ForeignKey(AreaSaber, on_delete=models.PROTECT, verbose_name="Área do Saber")

    class Meta:
        verbose_name = "Disciplina"
        verbose_name_plural = "Disciplinas"

    def __str__(self):
        return self.nome

# RF14
class DisciplinaCurso(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso")
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    turno = models.ForeignKey(Turno, on_delete=models.PROTECT, verbose_name="Turno")
    carga_horaria = models.IntegerField(verbose_name="Carga Horária (horas)")

    class Meta:
        verbose_name = "Disciplina por Curso"
        verbose_name_plural = "Disciplinas por Cursos"

    def __str__(self):
        return f"{self.disciplina.nome} em {self.curso.nome}"

# RF11
class Turma(models.Model):
    nome = models.CharField(max_length=50, verbose_name="Nome da Turma")
    turno = models.ForeignKey(Turno, on_delete=models.PROTECT, verbose_name="Turno")
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso")

    class Meta:
        verbose_name = "Turma"
        verbose_name_plural = "Turmas"

    def __str__(self):
        return f"{self.nome} - {self.curso.nome}"

# RF08
class Matricula(models.Model):
    instituicao = models.ForeignKey(Instituicao, on_delete=models.CASCADE, verbose_name="Instituição")
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso")
    pessoa = models.ForeignKey(Estudante, on_delete=models.CASCADE, verbose_name="Estudante")
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE, verbose_name="Turma")
    data_inicio = models.DateField(verbose_name="Data de Início")
    data_previsao_termino = models.DateField(verbose_name="Previsão de Término")

    class Meta:
        verbose_name = "Matrícula"
        verbose_name_plural = "Matrículas"

    def __str__(self):
        return f"Matrícula de {self.pessoa.nome} em {self.curso.nome}"

# RF09
class Avaliacao(models.Model):
    descricao = models.CharField(max_length=200, verbose_name="Descrição")
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso")
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    tipo_avaliacao = models.ForeignKey(TipoAvaliacao, on_delete=models.PROTECT, verbose_name="Tipo de Avaliação")
    nota = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Nota")

    class Meta:
        verbose_name = "Avaliação"
        verbose_name_plural = "Avaliações"

    def __str__(self):
        return f"{self.descricao} em {self.disciplina.nome}"

# RF10
class Frequencia(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso")
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    pessoa = models.ForeignKey(Estudante, on_delete=models.CASCADE, verbose_name="Estudante")
    numero_faltas = models.IntegerField(verbose_name="Número de Faltas")
    data = models.DateField(verbose_name="Data da Frequência")

    class Meta:
        verbose_name = "Frequência"
        verbose_name_plural = "Frequências"

    def __str__(self):
        return f"Faltas de {self.pessoa.nome} em {self.disciplina.nome}"

# RF13
class Ocorrencia(models.Model):
    descricao = models.TextField(verbose_name="Descrição")
    data = models.DateField(verbose_name="Data da Ocorrência")
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso")
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE, verbose_name="Pessoa") # Pode ser Estudante ou Professor

    class Meta:
        verbose_name = "Ocorrência"
        verbose_name_plural = "Ocorrências"

    def __str__(self):
        return f"Ocorrência de {self.pessoa.nome}"