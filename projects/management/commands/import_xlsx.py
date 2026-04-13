"""
Management command to import data from the existing xlsx file.
Usage: python manage.py import_xlsx path/to/file.xlsx --project "ПЛ-10 кВ"
"""
from django.core.management.base import BaseCommand
from projects.models import Project, PoleType
from materials.models import MaterialEntry, CATEGORY_CHOICES
from openpyxl import load_workbook
from decimal import Decimal, InvalidOperation


def cell_str(v):
    """Перетворює будь-яке значення клітинки xlsx на рядок або None."""
    if v is None:
        return None
    return str(v).strip() or None


def cell_num(v):
    """Перетворює значення клітинки на число або None."""
    if v is None:
        return None
    try:
        return float(str(v))
    except (ValueError, TypeError):
        return None


class Command(BaseCommand):
    help = 'Імпортує дані з xlsx файлу Google Таблиць'

    def add_arguments(self, parser):
        parser.add_argument('xlsx_path', type=str, help='Шлях до xlsx файлу')
        parser.add_argument('--project', type=str, default='Імпортований проєкт', help='Назва проєкту')
        parser.add_argument('--clear', action='store_true', help='Видалити проєкт з такою назвою перед імпортом')

    def handle(self, *args, **options):
        path = options['xlsx_path']
        project_name = options['project']

        if options['clear']:
            Project.objects.filter(name=project_name).delete()
            self.stdout.write(f'Видалено старий проєкт «{project_name}»')

        wb = load_workbook(path, data_only=True)

        # Читаємо лист "Ввід" — нормалізуємо всі значення
        ws_vvid = wb['Ввід']
        vvid_rows = list(ws_vvid.iter_rows(min_row=2, values_only=True))
        pole_data = [
            (cell_str(r[0]), cell_num(r[1]))
            for r in vvid_rows
            if cell_str(r[0]) and cell_num(r[1]) is not None
        ]

        # Читаємо лист "Довідник матеріалів"
        ws_dir = wb['Довідник матеріалів']
        dir_rows = list(ws_dir.iter_rows(min_row=3, values_only=True))

        # Створюємо проєкт
        project = Project.objects.create(
            name=project_name,
            description=f'Імпортовано з {path}'
        )
        self.stdout.write(f'Створено проєкт: {project.name}')

        # Створюємо типи опор
        pole_type_map = {}
        for i, (name, qty) in enumerate(pole_data):
            pt = PoleType.objects.create(
                project=project,
                name=name,
                quantity=int(qty),
                order=i
            )
            pole_type_map[name] = pt
            self.stdout.write(f'  Тип опори: {name} × {int(qty)}')

        # Словник дозволених категорій
        valid_cats = {c[0] for c in CATEGORY_CHOICES}

        # Мапи для нормалізації
        unit_map = {
            'м': 'м', 'кг': 'кг', 'км': 'км',
            'комлпект': 'комплект', 'комплект': 'комплект', 'шт': 'шт',
        }

        # Імпортуємо матеріали
        count = 0
        for row in dir_rows:
            if not row or len(row) < 5:
                continue

            tip_opory = cell_str(row[0])
            typ_mat   = cell_str(row[1])
            marka     = cell_str(row[2])
            od_vim    = cell_str(row[3])
            kil_raw   = cell_num(row[4])

            if not tip_opory or not typ_mat or typ_mat == 'Тип матеріалу':
                continue
            if tip_opory not in pole_type_map:
                continue
            if not marka or kil_raw is None:
                continue

            unit = unit_map.get((od_vim or 'шт').lower(), 'шт')
            category = typ_mat if typ_mat in valid_cats else 'Інше'

            try:
                qty_decimal = Decimal(str(kil_raw))
            except InvalidOperation:
                self.stdout.write(f'  ⚠ Пропущено: {marka} — невірна кількість «{kil_raw}»')
                continue

            MaterialEntry.objects.create(
                pole_type=pole_type_map[tip_opory],
                category=category,
                brand=marka,
                unit=unit,
                quantity_per_pole=qty_decimal
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Імпорт завершено! Проєкт «{project_name}»: '
            f'{len(pole_type_map)} типів опор, {count} матеріалів.'
        ))