from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.http import HttpResponse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from django.urls import reverse_lazy

from birthday.forms import BirthdayForm
from birthday.models import Birthday
from birthday.utils import calculate_birthday_countdown

from birthday.forms import BirthdayForm
from birthday.models import Birthday
from birthday.utils import calculate_birthday_countdown

class OnlyAuthorMixin(UserPassesTestMixin):
    def test_func(self):
        object = self.get_object()
        return object.author == self.request.user

@login_required
def simple_view(request):
    return HttpResponse('Страница для залогиненных пользователей!')
# def birthday(request):
#     form = BirthdayForm(request.POST or None)
#     # Создаём словарь контекста сразу после инициализации формы.
#     context = {'form': form}
#     # Если форма валидна...
#     if form.is_valid():
#         form.save()
#         # ...вызовем функцию подсчёта дней:
#         birthday_countdown = calculate_birthday_countdown(
#             # ...и передаём в неё дату из словаря cleaned_data.
#             form.cleaned_data['birthday']
#         )
#         # Обновляем словарь контекста: добавляем в него новый элемент.
#         context.update({'birthday_countdown': birthday_countdown})
#     return render(request, 'birthday/birthday.html', context)

# def birthday_list(request):
#     birthdays = Birthday.objects.all()
#     context = {'birthdays': birthdays}
#     return render(request, 'birthday/birthday_list.html', context)

class BirthdayCreateView(LoginRequiredMixin, CreateView):
    model = Birthday
    form_class = BirthdayForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class BirthdayUpdateView(LoginRequiredMixin, OnlyAuthorMixin, UpdateView):
    model = Birthday
    form_class = BirthdayForm

class BirthdayListView(LoginRequiredMixin, ListView):
    model = Birthday
    ordering = 'id'
    paginate_by = 10

class BirthdayDeleteView(LoginRequiredMixin, OnlyAuthorMixin, DeleteView):
    model = Birthday
    success_url = reverse_lazy('birthday:list')

class BirthdayDetailView(LoginRequiredMixin, OnlyAuthorMixin, DetailView):
    model = Birthday

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['birthday_countdown'] = calculate_birthday_countdown(
            self.object.birthday
        )
        return context 


# def birthday(request, pk=None):
#     if pk is not None:
#         instance = get_object_or_404(Birthday, pk=pk)
#     else:
#         instance = None
    
#     if request.method == 'POST':
#         form = BirthdayForm(
#             request.POST or None, 
#             files=request.FILES or None, 
#             instance=instance
#         )
    
#         if form.is_valid():
#             form.save()
#             birthday_countdown = calculate_birthday_countdown(
#                 form.cleaned_data['birthday']
#             )
#             context = {
#                 'form': form,
#                 'birthday_countdown': birthday_countdown
#             }
#             return render(request, 'birthday/birthday.html', context)
#     else:
#         form = BirthdayForm(instance=instance)
#     context = {'form': form}
#     return render(request, 'birthday/birthday.html', context)

# def birthday_list(request):
#     birthdays = Birthday.objects.all().order_by('id')
#     paginator = Paginator(birthdays, 10)
#     page_number = request.GET.get('page')
#     page_obj = paginator.get_page(page_number)
#     context = {{'page_obj': page_obj}}
#     return render(request, 'birthday/birthday_list.html', context)


# def delete_birthday(request, pk):
#     instance = get_object_or_404(Birthday, pk=pk)
#     form = BirthdayForm(instance=instance)
#     context = {'form': form}
#     if request.method == 'POST':
#         instance.delete()
#         return redirect('birthday:list')
#     return render(request, 'birthday/birthday.html', context)
