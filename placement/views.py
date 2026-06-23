from django.db import connection
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Company, Application
from .forms import StudentForm, CompanyForm, ApplicationForm


def dashboard(request):
    context = {
        'student_count': Student.objects.count(),
        'company_count': Company.objects.count(),
        'application_count': Application.objects.count(),
        'selected_count': Application.objects.filter(status='Selected').count(),
    }
    return render(request, 'placement/dashboard.html', context)


def student_list(request):
    query = request.GET.get('q', '')
    students = Student.objects.all().order_by('name')
    if query:
        students = students.filter(name__icontains=query)
    return render(request, 'placement/student_list.html', {'students': students, 'query': query})


def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'placement/form.html', {'form': form, 'title': 'Add Student'})


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'placement/form.html', {'form': form, 'title': 'Edit Student'})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'placement/confirm_delete.html', {'object': student, 'title': 'Delete Student'})


def company_list(request):
    companies = Company.objects.all().order_by('company_name')
    return render(request, 'placement/company_list.html', {'companies': companies})


def company_create(request):
    form = CompanyForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('company_list')
    return render(request, 'placement/form.html', {'form': form, 'title': 'Add Company'})


def company_update(request, pk):
    company = get_object_or_404(Company, pk=pk)
    form = CompanyForm(request.POST or None, instance=company)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('company_list')
    return render(request, 'placement/form.html', {'form': form, 'title': 'Edit Company'})


def company_delete(request, pk):
    company = get_object_or_404(Company, pk=pk)
    if request.method == 'POST':
        company.delete()
        return redirect('company_list')
    return render(request, 'placement/confirm_delete.html', {'object': company, 'title': 'Delete Company'})


def eligible_students(request, pk):
    company = get_object_or_404(Company, pk=pk)

    sql = """
    SELECT id, name, email, department, cgpa, arrears, skills
    FROM placement_student
    WHERE cgpa >= %s AND arrears <= %s
    ORDER BY cgpa DESC
    """

    with connection.cursor() as cursor:
        cursor.execute(sql, [company.min_cgpa, company.max_arrears_allowed])
        columns = [col[0] for col in cursor.description]
        students = [dict(zip(columns, row)) for row in cursor.fetchall()]

    return render(request, 'placement/eligible_students.html', {
        'company': company,
        'students': students,
        'sql': sql,
    })


def application_list(request):
    applications = Application.objects.select_related('student', 'company').all().order_by('-applied_date')
    return render(request, 'placement/application_list.html', {'applications': applications})


def application_create(request):
    form = ApplicationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('application_list')
    return render(request, 'placement/form.html', {'form': form, 'title': 'Add Application'})


def application_update(request, pk):
    application = get_object_or_404(Application, pk=pk)
    form = ApplicationForm(request.POST or None, instance=application)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('application_list')
    return render(request, 'placement/form.html', {'form': form, 'title': 'Edit Application'})


def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk)
    if request.method == 'POST':
        application.delete()
        return redirect('application_list')
    return render(request, 'placement/confirm_delete.html', {'object': application, 'title': 'Delete Application'})


def reports(request):
    sql = """
    SELECT c.company_name, c.role, COUNT(a.id) AS total_applications
    FROM placement_company c
    LEFT JOIN placement_application a ON c.id = a.company_id
    GROUP BY c.id, c.company_name, c.role
    ORDER BY total_applications DESC
    """

    with connection.cursor() as cursor:
        cursor.execute(sql)
        columns = [col[0] for col in cursor.description]
        report_rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

    return render(request, 'placement/reports.html', {'report_rows': report_rows, 'sql': sql})
