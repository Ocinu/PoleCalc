from collections import defaultdict
from decimal import Decimal
from materials.models import MaterialEntry, CATEGORY_CHOICES

CATEGORY_ORDER = [c[0] for c in CATEGORY_CHOICES]


def build_specification(project):
    """
    Зводить всі матеріали проєкту в специфікацію, згруповану по категоріях.
    Повертає список словників: [{category, brand, unit, total_quantity}, ...]
    """
    entries = MaterialEntry.objects.filter(
        pole_type__project=project
    ).select_related('pole_type')

    # Агрегуємо: (category, brand, unit) → сума
    agg = defaultdict(Decimal)
    meta = {}

    for e in entries:
        if e.pole_type.quantity == 0:
            continue
        key = (e.category, e.brand, e.unit)
        agg[key] += e.total_quantity
        meta[key] = {'category': e.category, 'brand': e.brand, 'unit': e.unit}

    # Сортуємо за категорією (по CATEGORY_ORDER) потім по марці
    def sort_key(k):
        cat = k[0]
        try:
            return CATEGORY_ORDER.index(cat), k[1]
        except ValueError:
            return 999, k[1]

    rows = []
    for key in sorted(agg.keys(), key=sort_key):
        rows.append({
            'category': meta[key]['category'],
            'brand': meta[key]['brand'],
            'unit': meta[key]['unit'],
            'total': agg[key],
        })

    # Групуємо по категоріях для відображення
    grouped = defaultdict(list)
    for row in rows:
        grouped[row['category']].append(row)

    # Зберігаємо порядок
    result = []
    seen = []
    pos = 1
    for row in rows:
        if row['category'] not in seen:
            seen.append(row['category'])
            result.append({
                'category': row['category'],
                'items': [],
            })
        result[-1]['items'].append({**row, 'pos': pos})
        pos += 1

    return result