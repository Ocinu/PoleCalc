from django.db import models


class Project(models.Model):
    name = models.CharField('Назва', max_length=255)
    description = models.TextField('Опис', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Проєкт'
        verbose_name_plural = 'Проєкти'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class PoleType(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='pole_types')
    name = models.CharField('Тип опори', max_length=100)
    quantity = models.PositiveIntegerField('Кількість опор', default=0)
    notes = models.CharField('Примітки', max_length=255, blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Тип опори'
        verbose_name_plural = 'Типи опор'
        ordering = ['order', 'name']

    def __str__(self):
        return f'{self.name} ({self.quantity} шт.)'