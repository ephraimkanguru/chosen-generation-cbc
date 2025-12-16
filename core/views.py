from django.shortcuts import render
from .models import Mark

def report_view(request):
    marks = Mark.objects.all()
    total = sum(m.score for m in marks)
    count = marks.count()
    average = total / count if count else 0

    if average >= 80:
        overall = "Excellent Performance"
    elif average >= 60:
        overall = "Good Performance"
    elif average >= 40:
        overall = "Fair Performance"
    else:
        overall = "Needs Improvement"

    return render(request, 'report.html', {
        'marks': marks,
        'average': average,
        'overall': overall,
        'school': 'Chosen Generation Academy'
    })
