from django.db import models
from django.contrib.auth.models import User

# ==========================================
# 0. PROFILS UTILISATEURS ET PORTAIL
# ==========================================

class UserProfile(models.Model):
    CHOIX_ENTREPRISE = [
        ('OVAMS', 'OVAMS Microfinance'),
        ('ECELAG', 'ECELAG Agro-Pastoral'),
        ('ADMIN', 'Administrateur Global (Portail)'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    entreprise = models.CharField(max_length=10, choices=CHOIX_ENTREPRISE)

    def __str__(self):
        return f"{self.user.username} - {self.entreprise}"

# ==========================================
# 1. MODÈLES MICROFINANCE (OVAMS)
# ==========================================

class Agent(models.Model):
    nom = models.CharField(max_length=100)
    code_agent = models.CharField(max_length=10, unique=True, null=True)
    commission_taux = models.DecimalField(max_digits=5, decimal_places=2, help_text="En %")

    def __str__(self):
        return f"{self.nom} ({self.code_agent})"

class Abonne(models.Model):
    SEXE = [('M', 'Masculin'), ('F', 'Féminin')]
    
    # Identité
    carnet = models.CharField(max_length=50, unique=True)
    nom = models.CharField(max_length=100)
    post_nom = models.CharField(max_length=100, blank=True, null=True)
    pre_nom = models.CharField(max_length=100)
    sexe = models.CharField(max_length=1, choices=SEXE, default='M')
    
    # Naissance & Localisation
    lieu_naissance = models.CharField(max_length=100, blank=True, null=True)
    date_naissance = models.DateField(null=True, blank=True)
    telephone = models.CharField(max_length=20)
    adresse = models.TextField()
    reference_contact = models.CharField(max_length=100, blank=True, null=True)
    
    # Administratif
    agent_responsable = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True, blank=True)
    date_inscription = models.DateField()
    
    # Finances
    solde_cdf = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    solde_usd = models.DecimalField(max_digits=15, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.carnet} - {self.nom} {self.pre_nom}"

class Transaction(models.Model):
    TYPES = [('VERSEMENT', 'Versement'), ('RETRAIT', 'Retrait')]
    DEVISES = [('CDF', 'Franc Congolais'), ('USD', 'Dollar US')]
    
    abonne = models.ForeignKey(Abonne, on_delete=models.CASCADE)
    type_tr = models.CharField(max_length=20, choices=TYPES)
    montant = models.DecimalField(max_digits=15, decimal_places=2)
    devise = models.CharField(max_length=3, choices=DEVISES)
    date_tr = models.DateTimeField(auto_now_add=True)

class Pret(models.Model):
    STATUTS = [('EN_COURS', 'En cours'), ('SOLDE', 'Soldé'), ('RETARD', 'En retard')]
    client = models.ForeignKey(Abonne, on_delete=models.CASCADE)
    montant_principal = models.DecimalField(max_digits=15, decimal_places=2)
    devise = models.CharField(max_length=3, choices=[('CDF', 'CDF'), ('USD', 'USD')])
    taux_interet = models.DecimalField(max_digits=5, decimal_places=2)
    date_octroi = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUTS, default='EN_COURS')

class RemboursementPret(models.Model):
    pret = models.ForeignKey(Pret, on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=15, decimal_places=2)
    date_remboursement = models.DateField(auto_now_add=True)

# ==========================================
# 2. MODÈLES AGRO-PASTORAL (ECELAG)
# ==========================================

class PersonnelEcelag(models.Model):
    nom = models.CharField(max_length=100)
    post_nom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    poste = models.CharField(max_length=100)
    salaire_base = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nom} {self.post_nom} ({self.poste})"

class Presence(models.Model):
    STATUTS = [('PRESENT', 'Présent'), ('ABSENT', 'Absent'), ('RETARD', 'Retard')]
    personnel = models.ForeignKey(PersonnelEcelag, on_delete=models.CASCADE)
    date = models.DateField()
    statut = models.CharField(max_length=15, choices=STATUTS)

class Betail(models.Model):
    TYPES = [('BOVIN', 'Bovins'), ('PORCIN', 'Porcins'), ('VOLAILLE', 'Volaille')]
    SANTE = [('Bon', 'Bonne santé'), ('Malade', 'Malade'), ('Traitement', 'Sous traitement')]
    
    code_identification = models.CharField(max_length=50, unique=True)
    type_animal = models.CharField(max_length=20, choices=TYPES)
    date_entree = models.DateField()
    poids_actuel = models.DecimalField(max_digits=7, decimal_places=2)
    etat_sante = models.CharField(max_length=20, choices=SANTE, default='Bon')

    def __str__(self):
        return f"{self.code_identification} - {self.type_animal}"

class Culture(models.Model):
    PARCELLES = [('P1', 'Parcelle 1'), ('P2', 'Parcelle 2'), ('B3', 'Bas-fond 3')]
    ETATS = [('SÈME', 'Semé'), ('CROISSANCE', 'En Croissance'), ('RECOLTE', 'Prêt pour récolte')]

    nom_plante = models.CharField(max_length=100)
    parcelle = models.CharField(max_length=10, choices=PARCELLES)
    date_semis = models.DateField()
    date_recolte_prevue = models.DateField()
    etat = models.CharField(max_length=20, choices=ETATS, default='SÈME')
    superficie = models.DecimalField(max_digits=5, decimal_places=2, help_text="En Hectares")

    def __str__(self):
        return f"{self.nom_plante} - {self.parcelle}"

class FinanceEcelag(models.Model):
    TYPES_FLUX = [('RECETTE', 'Recette'), ('DEPENSE', 'Dépense')]
    DEVISES = [('CDF', 'CDF'), ('USD', 'USD')]
    
    libelle = models.CharField(max_length=200)
    type_flux = models.CharField(max_length=10, choices=TYPES_FLUX)
    montant = models.DecimalField(max_digits=15, decimal_places=2)
    devise = models.CharField(max_length=3, choices=DEVISES)
    date_op = models.DateField(auto_now_add=True)

# ==========================================
# 3. GESTION DES STOCKS ALIMENTS
# ==========================================

class StockAliment(models.Model):
    nom = models.CharField(max_length=100)
    quantite_sac = models.IntegerField(help_text="Nombre de sacs en stock")
    poids_par_sac = models.DecimalField(max_digits=5, decimal_places=2, help_text="Poids en KG")
    date_achat = models.DateField()
    prix_achat_total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nom} ({self.quantite_sac} sacs)"

class ConsommationAliment(models.Model):
    TYPES_BETAIL = [('BOVIN', 'Bovins'), ('PORCIN', 'Porcins'), ('VOLAILLE', 'Volaille')]
    
    aliment = models.ForeignKey(StockAliment, on_delete=models.CASCADE)
    quantite_kg = models.DecimalField(max_digits=7, decimal_places=2)
    date_distribution = models.DateField(auto_now_add=True)
    type_betail = models.CharField(max_length=20, choices=TYPES_BETAIL)