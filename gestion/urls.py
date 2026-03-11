from django.urls import path
from . import views 

urlpatterns = [
    # --- ACCUEIL & AUTHENTIFICATION ---
    # La racine redirige vers le login via le décorateur @login_required dans views.dashboard
    path('', views.dashboard, name='index'), 
    
    path('choix-entreprise/', views.choix_entreprise, name='choix_entreprise'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('utilisateurs/', views.gestion_utilisateurs, name='gestion_utilisateurs'),
    path('utilisateurs/supprimer/<int:user_id>/', views.supprimer_utilisateur, name='supprimer_utilisateur'),

    # --- MICROFINANCE (OVAMS) ---
    path('microfinance/dashboard/', views.dashboard, name='dashboard'),
    path('inscription/', views.inscription, name='inscription'),
    path('repertoire/', views.repertoire_clients, name='repertoire_clients'),
    path('repertoire/export/', views.export_repertoire, name='export_repertoire'),
    path('repertoire/import/', views.import_repertoire, name='import_repertoire'),
    path('modifier-abonne/<int:id>/', views.modifier_abonne, name='modifier_abonne'),
    path('supprimer-abonne/<int:id>/', views.supprimer_abonne, name='supprimer_abonne'),
    
    path('versement/', views.versement, name='versement'),
    path('retrait/', views.retrait, name='retrait'),
    path('journal/', views.journal_complet, name='journal_complet'),
    path('journal/export/', views.export_journal, name='export_journal'),
    path('journal/modifier/<int:id>/', views.modifier_transaction, name='modifier_transaction'),
    path('journal/supprimer/<int:id>/', views.supprimer_transaction, name='supprimer_transaction'),
    path('recu-tr/<int:transaction_id>/', views.recu_transaction, name='recu_transaction'),

    # --- CRÉDITS & AGENTS ---
    path('credit/nouveau/', views.nouveau_pret, name='nouveau_pret'),
    path('credit/rembourser/', views.rembourser_pret, name='rembourser_pret'),
    path('credit/journal/', views.journal_prets, name='journal_prets'),
    path('credit/modifier/<int:id>/', views.modifier_pret, name='modifier_pret'),
    path('credit/supprimer/<int:id>/', views.supprimer_pret, name='supprimer_pret'),

    path('ajouter-agent/', views.ajouter_agent, name='ajouter_agent'),
    path('commissions/', views.commissions_agents, name='commissions_agents'),
    path('agent/supprimer/<int:id>/', views.supprimer_agent, name='supprimer_agent'),

    # --- CAISSE INTERNE ---
    path('caisse/journal/', views.journal_caisse, name='journal_caisse'),
    path('caisse/entree/', views.entree_caisse, name='entree_caisse'),
    path('caisse/sortie/', views.sortie_caisse, name='sortie_caisse'),
    path('caisse/modifier/<int:id>/', views.modifier_operation_caisse, name='modifier_operation_caisse'),
    path('caisse/supprimer/<int:id>/', views.supprimer_operation_caisse, name='supprimer_operation_caisse'),

    # --- AGRO-PASTORAL (ECELAG) ---
    path('ecelag/dashboard/', views.ecelag_dashboard, name='ecelag_dashboard'),
    path('ecelag/presence/', views.gestion_personnel, name='ecelag_presence'),
    path('ecelag/betail/', views.inventaire_betail, name='inventaire_betail'),
    path('ecelag/cultures/', views.suivi_cultures, name='suivi_cultures'),
    path('ecelag/finance/ajouter/', views.ecelag_finance_view, name='ecelag_finance_add'),
    path('ecelag/consommation/', views.distribuer_aliment, name='distribuer_aliment'),
    path('ecelag/betail/ajouter/', views.ajouter_animal, name='ajouter_animal'),
]