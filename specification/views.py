from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from projects.models import Project
from .logic import build_specification
import io


def specification_view(request, project_pk):
    project = get_object_or_404(Project, pk=project_pk)
    spec = build_specification(project)
    total_items = sum(len(g['items']) for g in spec)
    return render(request, 'specification/view.html', {
        'project': project,
        'spec': spec,
        'total_items': total_items,
    })


def specification_export_xlsx(request, project_pk):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter

    project = get_object_or_404(Project, pk=project_pk)
    spec = build_specification(project)

    wb = Workbook()
    ws = wb.active
    ws.title = 'Специфікація'

    thin = Side(style='thin', color='000000')
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    header_fill = PatternFill('solid', start_color='1F4E79')
    cat_fill = PatternFill('solid', start_color='D6E4F0')

    headers = ['№', 'Категорія', 'Марка / Назва', 'Од. вим.', 'Загальна кількість']
    widths = [5, 35, 30, 10, 18]
    for i, (h, w) in enumerate(zip(headers, widths), 1):
        c = ws.cell(row=1, column=i, value=h)
        c.font = Font(name='Arial', bold=True, color='FFFFFF', size=10)
        c.fill = header_fill
        c.alignment = Alignment(horizontal='center', vertical='center')
        c.border = border
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[1].height = 30

    row_num = 2
    pos = 1
    for group in spec:
        ws.merge_cells(start_row=row_num, start_column=1, end_row=row_num, end_column=5)
        c = ws.cell(row=row_num, column=1, value=group['category'])
        c.font = Font(name='Arial', bold=True, size=10)
        c.fill = cat_fill
        c.alignment = Alignment(horizontal='left', vertical='center')
        for col in range(1, 6):
            ws.cell(row=row_num, column=col).border = border
        row_num += 1

        for item in group['items']:
            kil = float(item['total'])
            kil = int(kil) if kil == int(kil) else round(kil, 2)
            vals = [pos, item['category'], item['brand'], item['unit'], kil]
            for col, v in enumerate(vals, 1):
                c = ws.cell(row=row_num, column=col, value=v)
                c.font = Font(name='Arial', size=10)
                c.border = border
                c.alignment = Alignment(horizontal='center' if col in [1, 4, 5] else 'left', vertical='center')
            row_num += 1
            pos += 1

    ws.freeze_panes = 'A2'

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)

    filename = f'specification_{project.pk}.xlsx'
    response = HttpResponse(
        buf.read(),
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response