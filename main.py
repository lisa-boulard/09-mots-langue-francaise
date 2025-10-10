"""
Module principal pour le traitement des mots de la langue française.
Contient les fonctions de lecture, filtrage et recherche dans le corpus.
"""
#### Imports et définition des variables globales
import random
import csv

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

def read_data(FILENAME):
    """
    Lit le fichier de corpus et retourne la liste des mots (minuscules, espaces retirés).
    Les lignes vides sont incluses comme chaînes vides.

    Args:
        FILENAME (str): nom du fichier à lire

    Returns:
        list: liste des mots du corpus
    """
    mots = []
    with open(FILENAME,mode='r',encoding='utf-8') as f:
        for line in f:
            mot = line.strip().lower()
            mots.append(mot)
    return mots


def ensemble_mots(filename):
    """
    Crée un ensemble de mots à partir du fichier donné, en excluant les mots vides.

    Args:
        filename (str): nom du fichier à lire

    Returns:
        set: ensemble des mots du corpus
    """
    """
    Retourne le sous-ensemble des mots ayant exactement n lettres.

    Args:
        mots (set): ensemble de mots
        n (int): nombre de lettres

    Returns:
        set: sous-ensemble des mots de n lettres
    """
    """
    Retourne la liste triée des mots contenant la chaîne de caractères s.

    Args:
        mots (set): ensemble de mots
        s (str): chaîne à rechercher

    Returns:
        list: liste triée des mots contenant s
    """
    L = read_data(filename)
    s = set()
    for mot in L:
        if mot !='':
            s.add(mot)
    return s


def mots_de_n_lettres(mots,n):
    s=set()
    for i in mots:
        if len(i)==n:
            s.add(i)
    return s


def mots_avec(mots,s):
    sset=set()
    for i in mots:
        if s in i:
            sset.add(i)
    return sset


def cherche1(mots, start, stop, n):
    """
    Retourne le sous-ensemble des mots de n lettres commençant par start et finissant par stop.

    Args:
        mots (set): ensemble de mots
        start (str): préfixe
        stop (str): suffixe
        n (int): nombre de lettres

    Returns:
        set: sous-ensemble des mots correspondant
    """
    s=mots_de_n_lettres(mots, n)
    sset=set()
    for i in s:
        if i.startswith(start) and i.endswith(stop):
            sset.add(i)
    return sset

def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    sset=set()
    for i in mots:
        if len(i)>=nmin and len(i)<=nmax:
            if i.startswith(lstart) and i.endswith(lstop) and lmid in i:
                sset.add(i)
    return sset


def main():
    # Création de l'ensemble des mots
    mots_set = ensemble_mots(FILENAME)

    # Vérification de la présence de certains mots
    for mot in ["glomérules", "procrastinateur", "dangerosité", "gratifiant"]:
        if mot.lower() in mots_set:
            print(f"'{mot}' est présent.")
        else:
            print(f"'{mot}' est absent.")

    # Exemples d'utilisation des fonctions
    m17 = mots_de_n_lettres(mots_set, 17)
    print(f"Nombre de mots de 17 lettres : {len(m17)}")
    print("Exemples :", random.sample(list(m17), min(10, len(m17))))

    mk = mots_avec(mots_set, 'k')
    print(f"Nombre de mots avec 'k' : {len(mk)}")
    print("Exemples :", random.sample(list(mk), min(5, len(mk))))

    moo = mots_avec(mots_set, 'oo')
    print(f"Nombre de mots avec 'oo' : {len(moo)}")
    print("Exemples :", random.sample(list(moo), min(5, len(moo))))

    mz14 = cherche1(mots_set, 'z', '', 14)
    print("Mots de 14 lettres commençant par 'z' :", mz14)

    m21z = cherche1(mots_set, '', 'z', 18)
    print("Mots de 18 lettres finissant par 'z' :", m21z)

    m_z = cherche1(mots_set, 'z', 'z', 7)
    print("Mots de 7 lettres commençant et finissant par 'z' :", m_z)

    mab17ez = mots_avec(cherche1(mots_set, 'sur', 'ons', 17), 'x')
    print("Mots de 17 lettres commençant par 'sur',finissant par 'ons' et contenant 'x' :", mab17ez)

    mab17ez2 = cherche2(mots_set, 'a', 'b', 'z', 16, 16)
    print("Recherche complexe :", mab17ez2)



if __name__ == "__main__":
    main()
