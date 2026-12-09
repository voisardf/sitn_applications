from django.conf import settings
from django.contrib.gis.db import models
from django.utils.translation import gettext_lazy as _

SCHEMA = 'sene_chantier"."'

class SearchSatac(models.Model):
    """FTS sur no. SATAC"""

    idobj = models.CharField(max_length=40, primary_key=True)
    instance_id = models.BigIntegerField()  # no. SATAC
    search_satac = models.CharField(max_length=30)  # label
    geom = models.PointField(srid=settings.DEFAULT_SRID)

    class Meta:
        managed = False
        db_table = 'searchtables"."search_satac'
        verbose_name = _("Recherche SATAC")

    def __str__(self):
        return self.search_satac


class At034AutorisationConstruire(models.Model):
    """Permis de construire"""

    idobj = models.CharField(max_length=40, primary_key=True)
    instance_id = models.BigIntegerField()  # no. SATAC
    debut_enquete = models.DateField(null=True)
    fin_enquete = models.DateField(null=True)
    cadastre = models.CharField(max_length=200, null=True)
    commune = models.CharField(max_length=100, null=True)
    idcom = models.SmallIntegerField(null=True)  # numcom
    categorie_ouvrage = models.CharField(max_length=200, null=True)
    type_construction = models.CharField(max_length=200, null=True)
    etat_dossier = models.CharField(max_length=200, null=True)
    parcelle = models.TextField(null=True)
    requerant = models.TextField(null=True)
    description_ouvrage = models.TextField(null=True)
    geom = models.PointField(srid=settings.DEFAULT_SRID)

    class Meta:
        managed = False
        db_table = 'amenagement"."at034_autorisation_construire'
        verbose_name = _("Autorisation de construire")

    def __str__(self):
        return str(self.instance_id)


class Commune(models.Model):
    idobj = models.CharField(max_length=40, primary_key=True)
    comnom = models.CharField(max_length=100)
    numcom = models.BigIntegerField()

    class Meta:
        managed = False
        db_table = 'general\".\"la3_limites_communales'

    def __str__(self):
        return f"{self.comnom}"
    

class Chantier(models.Model):
    """Chantier contrôlé"""

    no_satac = models.BigIntegerField(_("N° SATAC"), unique=True)
    nom_site = models.CharField(_("Chantier"), max_length=250)
    adresse = models.CharField(_("Adresse"), max_length=250)
    commune = models.ForeignKey(
        Commune,
        on_delete=models.PROTECT,
        db_constraint=False,
        related_name="+",
        verbose_name=_("Commune"),
    )
    maitre_ouvrage = models.CharField(_("Maître d'ouvrage"), max_length=250)
    maitre_ouvrage_email = models.EmailField(_("E-Mail maître d'ouvrage"))
    entreprise_generale = models.CharField(
        _("Entreprise générale"), max_length=250, blank=True
    )
    date_creation = models.DateTimeField(_("Date création"), auto_now_add=True)
    date_maj = models.DateTimeField(_("Date actualisation"), auto_now=True)
    geom = models.PointField(
        _("Localisation"), srid=settings.DEFAULT_SRID, null=True, blank=True
    )

    class Meta:
        db_table = SCHEMA + "chantier"
        ordering = ["-date_maj"]
        permissions = [
            ("manage_dossiers", _("Peut utiliser le suivi de chantiers")),
        ]
        verbose_name = _("Chantier")
        verbose_name_plural = _("Chantiers")

    def __str__(self):
        return f"{self.no_satac} — {self.nom_site}"
    