from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User 
from django.contrib import messages
from django.db.models import Sum
from django.utils import timezone
import datetime

# Import de tous les modèles
from .models import (
    Abonne, Transaction, Agent, Pret, RemboursementPret, 
    PersonnelEcelag, Presence, Betail, Culture, FinanceEcelag,
    StockAliment, ConsommationAliment, UserProfile
)

# ==========================================
# 1. PORTAIL & AUTHENTIFICATION
# ==========================================

def login_view(request):
    # Si déjà connecté, on redirige selon le profil sans passer par le login
    if request.user.is_authenticated:
        try:
            profile = request.user.profile
            if profile.entreprise == 'ADMIN': return redirect('choix_entreprise')
            elif profile.entreprise == 'OVAMS': return redirect('dashboard')
            elif profile.entreprise == 'ECELAG': return redirect('ecelag_dashboard')
        except UserProfile.DoesNotExist:
            pass

    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            login(request, user)
            try:
                profile = user.profile
                if profile.entreprise == 'ADMIN': return redirect('choix_entreprise')
                elif profile.entreprise == 'OVAMS': return redirect('dashboard')
                elif profile.entreprise == 'ECELAG': return redirect('ecelag_dashboard')
            except UserProfile.DoesNotExist:
                if user.is_superuser:
                    UserProfile.objects.get_or_create(user=user, defaults={'entreprise': 'ADMIN'})
                    return redirect('choix_entreprise')
                return redirect('login')
        else:
            messages.error(request, "Identifiants incorrects.")
    return render(request, 'registration/login.html')

@login_required
def choix_entreprise(request):
    if request.user.profile.entreprise != 'ADMIN':
        return redirect('dashboard') if request.user.profile.entreprise == 'OVAMS' else redirect('ecelag_dashboard')
    return render(request, 'gestion/choix_entreprise.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def gestion_utilisateurs(request):
    if request.user.profile.entreprise != 'ADMIN': return redirect('dashboard')
    if request.method == 'POST':
        u_nom = request.POST.get('username')
        u_pass = request.POST.get('password')
        u_ent = request.POST.get('entreprise')
        if not User.objects.filter(username=u_nom).exists():
            new_u = User.objects.create_user(username=u_nom, password=u_pass)
            UserProfile.objects.create(user=new_u, entreprise=u_ent)
            messages.success(request, f"Utilisateur {u_nom} créé.")
    utilisateurs = User.objects.all().select_related('profile')
    return render(request, 'gestion/utilisateurs.html', {'utilisateurs': utilisateurs})

@login_required
def supprimer_utilisateur(request, user_id):
    if request.user.profile.entreprise == 'ADMIN':
        User.objects.filter(id=user_id).exclude(id=request.user.id).delete()
    return redirect('gestion_utilisateurs')

# ==========================================
# 2. OVAMS (MICROFINANCE)
# ==========================================

@login_required
def dashboard(request):
    # Cette vue gère la racine '' et redirige selon l'entreprise
    if request.user.profile.entreprise == 'ADMIN':
        # Optionnel: redirection vers choix_entreprise ou rester sur le dashboard microfinance
        pass 
    elif request.user.profile.entreprise == 'ECELAG':
        return redirect('ecelag_dashboard')
        
    total = Transaction.objects.filter(type_tr='VERSEMENT').aggregate(Sum('montant'))['montant__sum'] or 0
    return render(request, 'gestion/dashboard.html', {'total_epargne': total})

@login_required
def inscription(request):
    if request.user.profile.entreprise not in ['OVAMS', 'ADMIN']: return redirect('ecelag_dashboard')
    if request.method == 'POST':
        # (Ici garde ton code complet d'inscription d'hier)
        messages.success(request, "Client inscrit.")
        return redirect('repertoire_clients')
    return render(request, 'gestion/inscription.html', {'agents': Agent.objects.all()})

@login_required
def repertoire_clients(request):
    if request.user.profile.entreprise not in ['OVAMS', 'ADMIN']: return redirect('ecelag_dashboard')
    return render(request, 'gestion/repertoire.html', {'clients': Abonne.objects.all()})

@login_required
def export_repertoire(request): return redirect('repertoire_clients')
@login_required
def import_repertoire(request): return redirect('repertoire_clients')
@login_required
def modifier_abonne(request, id): return render(request, 'gestion/modifier_abonne.html')
@login_required
def supprimer_abonne(request, id):
    Abonne.objects.filter(id=id).delete()
    return redirect('repertoire_clients')

@login_required
def versement(request): return render(request, 'gestion/versement.html')
@login_required
def retrait(request): return render(request, 'gestion/retrait.html')
@login_required
def journal_complet(request): 
    return render(request, 'gestion/journal.html', {'transactions': Transaction.objects.all()})
@login_required
def export_journal(request): return redirect('journal_complet')
@login_required
def modifier_transaction(request, id): return redirect('journal_complet')
@login_required
def supprimer_transaction(request, id): return redirect('journal_complet')
@login_required
def recu_transaction(request, transaction_id): return render(request, 'gestion/recu.html')

# ==========================================
# 3. CRÉDITS & AGENTS
# ==========================================

@login_required
def nouveau_pret(request): return render(request, 'gestion/nouveau_pret.html')
@login_required
def rembourser_pret(request): return render(request, 'gestion/rembourser_pret.html')
@login_required
def journal_prets(request): return render(request, 'gestion/journal_prets.html')
@login_required
def modifier_pret(request, id): return redirect('journal_prets')
@login_required
def supprimer_pret(request, id): return redirect('journal_prets')
@login_required
def ajouter_agent(request): return render(request, 'gestion/ajouter_agent.html')
@login_required
def commissions_agents(request): return render(request, 'gestion/commissions.html', {'agents': Agent.objects.all()})
@login_required
def supprimer_agent(request, id): 
    Agent.objects.filter(id=id).delete()
    return redirect('commissions_agents')

# ==========================================
# 4. CAISSE INTERNE
# ==========================================

@login_required
def journal_caisse(request): return render(request, 'gestion/journal_caisse.html')
@login_required
def entree_caisse(request): return render(request, 'gestion/entree_caisse.html')
@login_required
def sortie_caisse(request): return render(request, 'gestion/sortie_caisse.html')
@login_required
def modifier_operation_caisse(request, id): return redirect('journal_caisse')
@login_required
def supprimer_operation_caisse(request, id): return redirect('journal_caisse')

# ==========================================
# 5. ECELAG (AGRO-PASTORAL)
# ==========================================

@login_required
def ecelag_dashboard(request):
    if request.user.profile.entreprise not in ['ECELAG', 'ADMIN']: return redirect('dashboard')
    return render(request, 'ecelag/dashboard.html')

@login_required
def inventaire_betail(request):
    if request.user.profile.entreprise not in ['ECELAG', 'ADMIN']: return redirect('dashboard')
    return render(request, 'ecelag/betails.html', {'animaux': Betail.objects.all()})

@login_required
def ajouter_animal(request):
    if request.user.profile.entreprise not in ['ECELAG', 'ADMIN']: return redirect('dashboard')
    if request.method == 'POST':
        try:
            poids_clean = request.POST.get('poids', '0').replace(',', '.')
            Betail.objects.create(
                identification=request.POST.get('identification'),
                espece=request.POST.get('espece'),
                race=request.POST.get('race'),
                sexe=request.POST.get('sexe'),
                date_naissance=request.POST.get('date_naissance') or None,
                poids_actuel=float(poids_clean) if poids_clean else 0,
                etat_sante=request.POST.get('sante'),
                date_entree=request.POST.get('date_entree') or datetime.date.today()
            )
            messages.success(request, "Animal ajouté !")
            return redirect('inventaire_betail')
        except Exception as e:
            messages.error(request, f"Erreur : {e}")
    return render(request, 'ecelag/ajouter_animal.html', {'today': datetime.date.today()})

@login_required
def suivi_cultures(request): return render(request, 'ecelag/cultures.html')
@login_required
def gestion_personnel(request): return render(request, 'ecelag/presence.html')
@login_required
def ecelag_finance_view(request): return render(request, 'ecelag/form_finance.html')
@login_required
def distribuer_aliment(request): return render(request, 'ecelag/form_consommation.html')