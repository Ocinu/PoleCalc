from django.db import models
from projects.models import PoleType


CATEGORY_CHOICES = [
    ('Опора', 'Опора'),
    ('Провід', 'Провід'),
    ('Кронштейн', 'Кронштейн'),
    ('Траверса', 'Траверса'),
    ('Ізолятор', 'Ізолятор'),
    ('Ковпачок', 'Ковпачок'),
    ("В'язка спіральна", "В'язка спіральна"),
    ("В'язка одностороння", "В'язка одностороння"),
    ('Ізолятор натяжний', 'Ізолятор натяжний'),
    ('Затискач натяжний', 'Затискач натяжний'),
    ('Затискач плашковий', 'Затискач плашковий'),
    ('Затискач апаратний', 'Затискач апаратний'),
    ('Затискач проколюючий', 'Затискач проколюючий'),
    ('Затискач відгалужувальний', 'Затискач відгалужувальний'),
    ('Затискач для підключення переносних заземлень', 'Затискач для підключення переносних заземлень'),
    ('Обмежувач перенапруг', 'Обмежувач перенапруг'),
    ("Кріплення під роз'єднувач", "Кріплення під роз'єднувач"),
    ("Роз'єднувач лінійний", "Роз'єднувач лінійний"),
    ('Бандажна стрічка', 'Бандажна стрічка'),
    ('Скріпа', 'Скріпа'),
    ('Захист', 'Захист'),
    ('Заземлення', 'Заземлення'),
    ('Штаба', 'Штаба'),
    ('Круг', 'Круг'),
    ('Інше', 'Інше'),
]

UNIT_CHOICES = [
    ('шт', 'шт'),
    ('м', 'м'),
    ('кг', 'кг'),
    ('комплект', 'комплект'),
    ('км', 'км'),
]


class MaterialEntry(models.Model):
    """Матеріал для конкретного типу опори в проєкті"""
    pole_type = models.ForeignKey(PoleType, on_delete=models.CASCADE, related_name='materials')
    category = models.CharField('Категорія', max_length=100, choices=CATEGORY_CHOICES)
    brand = models.CharField('Марка / Назва', max_length=255)
    unit = models.CharField('Од. вим.', max_length=20, choices=UNIT_CHOICES, default='шт')
    quantity_per_pole = models.DecimalField('Кількість на опору', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Матеріал'
        verbose_name_plural = 'Матеріали'
        ordering = ['category', 'brand']

    def __str__(self):
        return f'{self.category} — {self.brand}'

    @property
    def total_quantity(self):
        return self.quantity_per_pole * self.pole_type.quantity