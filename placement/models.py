from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50)
    cgpa = models.DecimalField(max_digits=4, decimal_places=2)
    arrears = models.PositiveIntegerField(default=0)
    skills = models.TextField(help_text="Example: Python, SQL, Django")
    resume_link = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Company(models.Model):
    company_name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    min_cgpa = models.DecimalField(max_digits=4, decimal_places=2)
    max_arrears_allowed = models.PositiveIntegerField(default=0)
    required_skills = models.TextField()
    package_lpa = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.company_name} - {self.role}"


class Application(models.Model):
    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Shortlisted', 'Shortlisted'),
        ('Rejected', 'Rejected'),
        ('Selected', 'Selected'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Applied')
    applied_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'company')

    def __str__(self):
        return f"{self.student.name} applied to {self.company.company_name}"
