from django.core.management.base import BaseCommand
from catalog.models import Category, Product

class Command(BaseCommand):
    help = "Заполняет БД тестовыми категориями и товарами"

    def handle(self, *args, **options):
        cat1, _ = Category.objects.get_or_create(name="Металлические двери")
        cat2, _ = Category.objects.get_or_create(name="Уличные")
        cat3, _ = Category.objects.get_or_create(name="Квартирные")

        Product.objects.get_or_create(
            name="Ravelin Steel 90",
            defaults={"description": "Надёжная входная дверь базового уровня.", "price": 29900, "category": cat1},
        )
        Product.objects.get_or_create(
            name="Ravelin Home Thermo",
            defaults={"description": "Усиленная конструкция и терморазрыв.", "price": 41500, "category": cat2},
        )
        Product.objects.get_or_create(
            name="Ravelin Safe Pro",
            defaults={"description": "Повышенная защита, усиленные замки.", "price": 52000, "category": cat1},
        )
        Product.objects.get_or_create(
            name="Ravelin Urban",
            defaults={"description": "Городская серия, лаконичный дизайн.", "price": 24800, "category": cat3},
        )
        Product.objects.get_or_create(
            name="Ravelin Loft",
            defaults={"description": "Стильный дизайн, улучшенная шумоизоляция.", "price": 33200, "category": cat3},
        )
        Product.objects.get_or_create(
            name="Ravelin Classic",
            defaults={"description": "Классическая отделка и надёжность.", "price": 27600, "category": cat3},
        )

        self.stdout.write(self.style.SUCCESS("Готово: тестовые данные добавлены."))
