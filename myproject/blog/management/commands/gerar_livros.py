from django.core.management.base import BaseCommand
from faker import Faker
from blog.models import Livro, Editora, Autor
import random
from datetime import datetime

class Command(BaseCommand):
    help = "Gera 100 livros com Faker"

    def handle(self, *args, **options):
        fake = Faker()

        editoras = list(Editora.objects.all())
        autores = list(Autor.objects.all())

        if not editoras or not autores:
            self.stdout.write(self.style.ERROR(
                "Você precisa cadastrar ao menos 1 editora e 1 autor antes de gerar livros."
            ))
            return

        for _ in range(100):
            livro = Livro.objects.create(
                ISBN=fake.isbn13(),
                titulo=fake.sentence(nb_words=4),
                publicacao=fake.date_between(start_date='-10y', end_date='today'),
                preco=round(random.uniform(10, 200), 2),
                estoque=random.randint(1, 100),
                editora=random.choice(editoras),
            )

            
            autores_escolhidos = random.sample(autores, random.randint(1, 2))
            livro.autores.add(*autores_escolhidos)

        self.stdout.write(self.style.SUCCESS("comando executado com sucesso!"))
