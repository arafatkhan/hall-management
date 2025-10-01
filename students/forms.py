from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit
from .models import Student, Seat, Allocation


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'roll', 'department', 'semester', 'phone', 'guardian_name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter student name'}),
            'roll': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter roll number'}),
            'department': forms.Select(attrs={'class': 'form-control'}),
            'semester': forms.Select(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'guardian_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter guardian name'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('name', css_class='form-group col-md-6 mb-3'),
                Column('roll', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Row(
                Column('department', css_class='form-group col-md-6 mb-3'),
                Column('semester', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Row(
                Column('phone', css_class='form-group col-md-6 mb-3'),
                Column('guardian_name', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Submit('submit', 'Save Student', css_class='btn btn-success')
        )


class AllocationForm(forms.Form):
    student = forms.ModelChoiceField(
        queryset=Student.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        empty_label="Select Student"
    )
    seat = forms.ModelChoiceField(
        queryset=Seat.objects.filter(status='vacant'),
        widget=forms.Select(attrs={'class': 'form-control'}),
        empty_label="Select Available Seat"
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('student', css_class='form-group col-md-6 mb-3'),
                Column('seat', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Submit('submit', 'Allocate Seat', css_class='btn btn-primary')
        )
        
        # Filter students who don't have active allocations
        active_student_ids = Allocation.objects.filter(release_date__isnull=True).values_list('student_id', flat=True)
        self.fields['student'].queryset = Student.objects.exclude(id__in=active_student_ids)