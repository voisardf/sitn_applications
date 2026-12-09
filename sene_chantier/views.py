from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic.base import TemplateView

class IndexView(PermissionRequiredMixin, TemplateView):
    permission_required = "sene_chantier.manage_dossiers"
    template_name = "sene_chantier/index.html"
