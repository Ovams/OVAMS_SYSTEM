from django.contrib import admin
from .models import (
    Abonne, Transaction, Agent, Pret, RemboursementPret, 
    PersonnelEcelag, Presence, Betail, Culture, FinanceEcelag,
    StockAliment, ConsommationAliment
)

# ==========================================
# 1. CONFIGURATION MICROFINANCE (OVAMS)
# ==========================================

@admin.register(Abonne)
class AbonneAdmin(admin.ModelAdmin):
    list_display = ('carnet', 'nom', 'pre_nom', 'telephone', 'date_inscription')
    search_fields = ('nom', 'carnet', 'telephone')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('abonne', 'type_tr', 'montant', 'devise', 'date_tr')
    list_filter = ('type_tr', 'devise', 'date_tr')

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('nom', 'commission_taux')

@admin.register(Pret)
class PretAdmin(admin.ModelAdmin):
    list_display = ('client', 'montant_principal', 'devise', 'statut', 'date_octroi')
    list_filter = ('statut',)

@admin.register(RemboursementPret)
class RemboursementAdmin(admin.ModelAdmin):
    list_display = ('pret', 'montant', 'date_remboursement')

# ==========================================
# 2. CONFIGURATION AGRO-PASTORAL (ECELAG)
# ==========================================

@admin.register(PersonnelEcelag)
class PersonnelEcelagAdmin(admin.ModelAdmin):
    list_display = ('nom', 'post_nom', 'poste', 'telephone')
    list_filter = ('poste',)

@admin.register(Presence)
class PresenceAdmin(admin.ModelAdmin):
    list_display = ('personnel', 'date', 'statut')
    list_filter = ('statut', 'date')

@admin.register(Betail)
class BetailAdmin(admin.ModelAdmin):
    list_display = ('code_identification', 'type_animal', 'etat_sante', 'poids_actuel')
    list_filter = ('type_animal', 'etat_sante')

@admin.register(Culture)
class CultureAdmin(admin.ModelAdmin):
    list_display = ('nom_plante', 'parcelle', 'date_semis', 'date_recolte_prevue')
    list_filter = ('parcelle',)

@admin.register(FinanceEcelag)
class FinanceEcelagAdmin(admin.ModelAdmin):
    list_display = ('libelle', 'type_flux', 'montant', 'devise', 'date_op')
    list_filter = ('type_flux', 'devise')

# --- GESTION DES ALIMENTS (Nouveaux Modèles) ---

@admin.register(StockAliment)
class StockAlimentAdmin(admin.ModelAdmin):
    list_display = ('nom', 'quantite_sac', 'poids_par_sac', 'date_achat')
    search_fields = ('nom',)

@admin.register(ConsommationAliment)
class ConsommationAdmin(admin.ModelAdmin):
    list_display = ('aliment', 'quantite_kg', 'type_betail', 'date_distribution')
    list_filter = ('type_betail', 'date_distribution')