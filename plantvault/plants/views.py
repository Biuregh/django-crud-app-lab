from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import login
from django.contrib.auth.views import redirect_to_login
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Plant, Watering, Tag
from .forms import PlantForm, WateringForm, TagForm, SignUpForm

class HomeView(TemplateView):
    template_name = 'home.html'

class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('plant_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)  
        return response

class OwnerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return obj.owner == self.request.user

class PlantListView(LoginRequiredMixin, ListView):
    model = Plant
    context_object_name = 'plants'
    template_name = 'plants/plant_list.html'

    def get_queryset(self):
        return Plant.objects.filter(owner=self.request.user)

class PlantDetailView(LoginRequiredMixin, DetailView):
    model = Plant
    context_object_name = 'plant'
    template_name = 'plants/plant_detail.html'

    def get_queryset(self):
        return Plant.objects.filter(owner=self.request.user)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['tags'] = Tag.objects.all()
        return ctx

class PlantCreateView(LoginRequiredMixin, CreateView):
    model = Plant
    form_class = PlantForm
    template_name = 'plants/plant_form.html'

    def form_valid(self, form):
        plant = form.save(commit=False)
        plant.owner = self.request.user
        plant.save()
        form.save_m2m()
        return redirect(plant.get_absolute_url())

class PlantUpdateView(LoginRequiredMixin, OwnerRequiredMixin, UpdateView):
    model = Plant
    form_class = PlantForm
    template_name = 'plants/plant_form.html'

class PlantDeleteView(LoginRequiredMixin, OwnerRequiredMixin, DeleteView):
    model = Plant
    success_url = reverse_lazy('plant_list')
    template_name = 'plants/plant_confirm_delete.html'

class WateringListView(LoginRequiredMixin, ListView):
    model = Watering
    context_object_name = 'waterings'
    template_name = 'waterings/watering_list.html'

    def get_queryset(self):
        return Watering.objects.filter(plant__owner=self.request.user)

class WateringCreateView(LoginRequiredMixin, CreateView):
    model = Watering
    form_class = WateringForm
    template_name = 'waterings/watering_form.html'

    def form_valid(self, form):
        plant = form.cleaned_data['plant']
        if plant.owner != self.request.user:
            return redirect_to_login(self.request.get_full_path())
        return super().form_valid(form)

class WateringUpdateView(LoginRequiredMixin, UpdateView):
    model = Watering
    form_class = WateringForm
    template_name = 'waterings/watering_form.html'

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.plant.owner != request.user:
            return redirect_to_login(request.get_full_path())
        return super().dispatch(request, *args, **kwargs)

class WateringDeleteView(LoginRequiredMixin, DeleteView):
    model = Watering
    template_name = 'waterings/watering_confirm_delete.html'

    def get_success_url(self):
        return self.object.plant.get_absolute_url()

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.plant.owner != request.user:
            return redirect_to_login(request.get_full_path())
        return super().dispatch(request, *args, **kwargs)

class TagListView(LoginRequiredMixin, ListView):
    model = Tag
    context_object_name = 'tags'
    template_name = 'tags/tag_list.html'

class TagCreateView(LoginRequiredMixin, CreateView):
    model = Tag
    form_class = TagForm
    template_name = 'tags/tag_form.html'
    success_url = reverse_lazy('tag_list')

class TagUpdateView(LoginRequiredMixin, UpdateView):
    model = Tag
    form_class = TagForm
    template_name = 'tags/tag_form.html'
    success_url = reverse_lazy('tag_list')

class TagDeleteView(LoginRequiredMixin, DeleteView):
    model = Tag
    template_name = 'tags/tag_confirm_delete.html'
    success_url = reverse_lazy('tag_list')

from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

@login_required
@require_POST
def add_tag_to_plant(request, plant_id, tag_id):
    plant = get_object_or_404(Plant, id=plant_id, owner=request.user)
    tag = get_object_or_404(Tag, id=tag_id)
    plant.tags.add(tag)
    return redirect(plant.get_absolute_url())

@login_required
@require_POST
def remove_tag_from_plant(request, plant_id, tag_id):
    plant = get_object_or_404(Plant, id=plant_id, owner=request.user)
    tag = get_object_or_404(Tag, id=tag_id)
    plant.tags.remove(tag)
    return redirect(plant.get_absolute_url())
