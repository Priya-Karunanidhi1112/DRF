from django.views import View
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm


class StudentListCreateView(View):
    def get(self, request):
        students_qs = Student.objects.all().order_by('-id')

        # ✅ ONLY this goes to JSON
        students_json = list(
            students_qs.values('id', 'name', 'age', 'course')
        )

        form = StudentForm()

        return render(request, 'index.html', {
            'students': students_qs,         # HTML
            'students_json': students_json,  # JS
            'form': form,
            'edit': False
        })

    def post(self, request):
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('home')


class StudentUpdateView(View):
    def get(self, request, id):
        try:
            student = Student.objects.get(id=id)
        except Student.DoesNotExist:
            return redirect('home')

        students_qs = Student.objects.all().order_by('-id')
        students_json = list(
            students_qs.values('id', 'name', 'age', 'course')
        )

        form = StudentForm(instance=student)

        return render(request, 'index.html', {
            'students': students_qs,
            'students_json': students_json,
            'form': form,
            'edit': True,
            'student_id': id
        })

    def post(self, request, id):
        try:
            student = Student.objects.get(id=id)
        except Student.DoesNotExist:
            return redirect('home')

        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()

        return redirect('home')


class StudentDeleteView(View):
    def get(self, request, id):
        try:
            student = Student.objects.get(id=id)
            student.delete()
        except Student.DoesNotExist:
            pass

        return redirect('home')