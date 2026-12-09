from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.db import IntegrityError, transaction
from django.shortcuts import resolve_url
from django.test import TestCase
from django.urls import reverse

from .models import Chantier


def make_chantier(no_satac=1001, **kwargs):
    # db_constraint=False: no Commune row needed (unmanaged table absent in tests)
    data = dict(
        no_satac=no_satac, nom_site="Site test", adresse="Rue test 1",
        commune_id="test", maitre_ouvrage="MO test",
        maitre_ouvrage_email="mo@example.com",
    )
    data.update(kwargs)
    return Chantier.objects.create(**data)


class AccessTests(TestCase):
    url = reverse("sene_chantier:index")

    def setUp(self):
        self.user = get_user_model().objects.create_user("inspecteur")

    def test_anonymous_redirected_to_login(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(resolve_url(settings.LOGIN_URL)))

    def test_without_permission_forbidden(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.url).status_code, 403)

    def test_with_permission_ok(self):
        self.user.user_permissions.add(Permission.objects.get(
            codename="manage_dossiers", content_type__app_label="sene_chantier"))
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.url).status_code, 200)


class ChantierTests(TestCase):
    def test_date_maj_updated_on_save(self):
        chantier = make_chantier()
        first = chantier.date_maj
        chantier.nom_site = "Modifié"
        chantier.save()
        self.assertGreater(chantier.date_maj, first)
        self.assertGreaterEqual(chantier.date_maj, chantier.date_creation)

    def test_no_satac_unique(self):
        make_chantier()
        with self.assertRaises(IntegrityError), transaction.atomic():
            make_chantier()

    def test_str(self):
        self.assertEqual(str(make_chantier()), "1001 — Site test")
