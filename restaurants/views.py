from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Restaurant

class RestaurantListView(ListView):
    model = Restaurant
    template_name = 'restaurants/restaurant_list.html'
    context_object_name = 'restaurants'
    paginate_by = 10

class RestaurantCreateView(CreateView):
    model = Restaurant
    template_name = 'restaurants/restaurant_form.html'
    fields = ['name', 'address', 'description', 'logo']
    success_url = reverse_lazy('restaurants:restaurant_list')

class RestaurantDetailView(DetailView):
    model = Restaurant
    template_name = 'restaurants/restaurant_detail.html'

class RestaurantUpdateView(UpdateView):
    model = Restaurant
    template_name = 'restaurants/restaurant_form.html'
    fields = ['name', 'address', 'description', 'logo']
    
    def get_success_url(self):
        return reverse_lazy('restaurants:restaurant_detail', kwargs={'pk': self.object.pk})

class RestaurantDeleteView(DeleteView):
    model = Restaurant
    template_name = 'restaurants/restaurant_confirm_delete.html'
    success_url = reverse_lazy('restaurants:restaurant_list')
