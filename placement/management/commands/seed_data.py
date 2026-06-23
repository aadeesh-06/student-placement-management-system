from django.core.management.base import BaseCommand
from placement.models import Student, Company, Application


class Command(BaseCommand):
    help = 'Creates sample placement data'

    def handle(self, *args, **kwargs):
        Application.objects.all().delete()
        Student.objects.all().delete()
        Company.objects.all().delete()

        s1 = Student.objects.create(name='Aadeesh Chandrasekar', email='aadeesh@example.com', department='CSE', cgpa=8.17, arrears=0, skills='Python, Django, SQL, JavaScript')
        s2 = Student.objects.create(name='Rahul Kumar', email='rahul@example.com', department='CSE', cgpa=7.50, arrears=1, skills='Java, SQL, HTML')
        s3 = Student.objects.create(name='Meena S', email='meena@example.com', department='IT', cgpa=8.90, arrears=0, skills='Python, SQL, CSS')

        c1 = Company.objects.create(company_name='TCS', role='Software Developer', min_cgpa=8.00, max_arrears_allowed=0, required_skills='Python, SQL, Problem Solving', package_lpa=9.00)
        c2 = Company.objects.create(company_name='Infosys', role='System Engineer', min_cgpa=7.00, max_arrears_allowed=1, required_skills='SQL, JavaScript, Communication', package_lpa=5.00)

        Application.objects.create(student=s1, company=c1, status='Shortlisted')
        Application.objects.create(student=s2, company=c2, status='Applied')
        Application.objects.create(student=s3, company=c1, status='Selected')

        self.stdout.write(self.style.SUCCESS('Sample placement data created successfully.'))
