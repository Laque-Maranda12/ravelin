from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название категории")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Product(models.Model):
    AVAIL_CHOICES = (
        ("in", "В наличии"),
        ("out", "Нет в наличии"),
    )
    name = models.CharField(max_length=200, verbose_name="Наименование двери")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    created_at = models.DateTimeField(auto_now_add=True)
    is_available = models.CharField(max_length=10, choices=AVAIL_CHOICES, default="in", verbose_name="Наличие")
    image = models.ImageField(upload_to="products/", blank=True, null=True, verbose_name="Изображение")


    class Meta:
        verbose_name = "Дверь"
        verbose_name_plural = "Двери"

    def __str__(self):
        return self.name


class Request(models.Model):
    STATUS_CHOICES = (
        ("Новая", "Новая"),
        ("В обработке", "В обработке"),
        ("Закрыта", "Закрыта"),
    )

    name = models.CharField(max_length=120, blank=True, verbose_name="Имя")
    phone = models.CharField(max_length=50, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Модель")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата")
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Новая", verbose_name="Статус")

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"

    def __str__(self):
        return f"Заявка №{self.id}"
