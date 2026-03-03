donnees = [
    ("Sara", "Math", 12, "G1"), ("Sara", "Info", 14, "G1"),
    ("Ahmed", "Math", 9, "G2"), ("Adam", "Chimie", 18, "G1"),
    ("Sara", "Math", 11, "G1"), ("Bouchra", "Info", "abc", "G2"),
    ("", "Math", 10, "G1"), ("Yassine", "Info", 22, "G2"),
    ("Ahmed", "Info", 13, "G2"), ("Adam", "Math", None, "G1"),
    ("Sara", "Chimie", 16, "G1"), ("Adam", "Info", 7, "G1"),
    ("Ahmed", "Math", 9, "G2"), ("Hana", "Physique", 15, "G3"),
    ("Hana", "Math", 8, "G3")
]
 #Partie 1:
def valider(enregistrement):
    nom, matiere, note, groupe = enregistrement
    if not (nom and matiere and groupe):
        return (False, "raison: note/nom/matière erronés")
    
    try:
        n = float(note)
        if 0 <= n <= 20:
            return (True, "")
        return (False, "raison: note/nom/matière erronés")
    except (ValueError, TypeError):
        return (False, "raison: note/nom/matière erronés")

valides = []
erreurs = []  
doublons_exact = set()  

for ligne in donnees:
    if donnees.count(ligne) > 1:
        doublons_exact.add(ligne)
        
    est_valide, raison = valider(ligne)
    if est_valide:
        valides.append((ligne[0], ligne[1], float(ligne[2]), ligne[3]))
    else:
        erreurs.append({"ligne": ligne, "raison": raison})
#Partie2
matieres_enseignees = {enr[1] for enr in valides}
structure_etudiants = {}
for nom, mat, note, grp in valides:
    if nom not in structure_etudiants:
        structure_etudiants[nom] = {}
    if mat not in structure_etudiants[nom]:
        structure_etudiants[nom][mat] = []
    structure_etudiants[nom][mat].append(note)
groupes_pedago = {}
for nom, mat, note, grp in valides:
    if grp not in groupes_pedago:
        groupes_pedago[grp] = set()
    groupes_pedago[grp].add(nom)
 #Partie3:
def somme_recursive(liste):
    if not liste:
        return 0
    return liste[0] + somme_recursive(liste[1:])

def calculer_moyenne(liste):
    if not liste:
        return 0
    return somme_recursive(liste) / len(liste)

stats_etudiants = {}
for etudiant, matieres in structure_etudiants.items():
    toutes_les_notes = []
    moyennes_matiere = {}
    
    for mat, notes in matieres.items():
        moyennes_matiere[mat] = calculer_moyenne(notes)
        toutes_les_notes.extend(notes)
    
    stats_etudiants[etudiant] = {
        "moyenne_generale": calculer_moyenne(toutes_les_notes),
        "par_matiere": moyennes_matiere
    }
#Partie4:
alertes = [] 

for etudiant, matieres in structure_etudiants.items():
    for mat, notes in matieres.items():
        if len(notes) > 1:
            alertes.append(f"DOUBLON NOTE : {etudiant} en {mat}")
    
    if len(matieres) < len(matieres_enseignees):
        alertes.append(f"PROFIL INCOMPLET : {etudiant}")

    toutes_n = [n for l in matieres.values() for n in l]
    if max(toutes_n) - min(toutes_n) > 10: # Seuil d'exemple
        alertes.append(f"INSTABILITÉ : {etudiant} (Écart important)")

for grp, membres in groupes_pedago.items():
    notes_grp = []
    for etudiant in membres:
        for m_notes in structure_etudiants[etudiant].values():
            notes_grp.extend(m_notes)
    
    if calculer_moyenne(notes_grp) < 10:
        alertes.append(f"GROUPE FAIBLE : {grp}")