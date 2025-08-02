from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView
)
from .models import Course, Lesson
from .forms import LessonForm
from django.views.generic import DetailView

class LessonListView(ListView):
    model = Lesson
    template_name = 'courses/lesson_list.html'
    context_object_name = 'lessons'

    def get_queryset(self):
        self.course = get_object_or_404(Course, id=self.kwargs['course_id'])
        return Lesson.objects.filter(course=self.course)

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        data['course'] = self.course
        return data


class LessonCreateView(CreateView):
    model = Lesson
    form_class = LessonForm
    template_name = 'courses/lesson_form.html'

    def get_initial(self):
        # gán course nếu muốn ẩn field course trong form
        return {'course': get_object_or_404(Course, id=self.kwargs['course_id'])}

    def form_valid(self, form):
        form.instance.course = get_object_or_404(Course, id=self.kwargs['course_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('courses:lesson_list', kwargs={'course_id': self.kwargs['course_id']})


class LessonUpdateView(UpdateView):
    model = Lesson
    form_class = LessonForm
    template_name = 'courses/lesson_form.html'

    def get_success_url(self):
        return reverse_lazy('courses:lesson_list', kwargs={'course_id': self.object.course.id})


class LessonDeleteView(DeleteView):
    model = Lesson
    template_name = 'courses/lesson_confirm_delete.html'
    context_object_name = 'lesson'

    def get_success_url(self):
        return reverse_lazy('courses:lesson_list', kwargs={'course_id': self.object.course.id})

class LessonDetailView(DetailView):
    model = Lesson
    template_name = 'courses/lesson_detail.html'
    context_object_name = 'lesson'