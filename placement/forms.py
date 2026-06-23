from django import forms
from .models import Student, Company, Application


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'department', 'cgpa', 'arrears', 'skills', 'resume_link']


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['company_name', 'role', 'min_cgpa', 'max_arrears_allowed', 'required_skills', 'package_lpa']


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['student', 'company', 'status']
