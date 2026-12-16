"""Un cœur rouge, avec derrière la courbe des rendez-vous acceptés selon chacun."""

import numpy as np
import matplotlib.pyplot as plt


def dessiner_coeur(rdv_par_personne, fichier=None):
    """Trace un cœur rouge par-dessus la courbe des rendez-vous acceptés.

    rdv_par_personne : dictionnaire {nom: pourcentage de rdv acceptés}
    fichier : chemin d'un fichier image où enregistrer la figure (facultatif)
    """
    fig, ax_courbe = plt.subplots(figsize=(10, 7))

    # 1. Derrière : la courbe des rdv acceptés
    noms = list(rdv_par_personne)
    valeurs = list(rdv_par_personne.values())
    ax_courbe.plot(noms, valeurs, marker="o", color="tab:blue", linewidth=2, alpha=0.6)
    for nom, valeur in zip(noms, valeurs):
        ax_courbe.annotate(f"{valeur:+d} %", (nom, valeur), textcoords="offset points",
                           xytext=(0, 10), ha="center", color="tab:blue", fontsize=11)
    ax_courbe.axhline(0, color="grey", linewidth=0.8)
    ax_courbe.set_ylabel("Rendez-vous acceptés (%)")
    ax_courbe.set_title("Rendez-vous acceptés selon chacun")

    # 2. Devant : le cœur, sur un second repère transparent posé exactement au même endroit
    ax_coeur = fig.add_axes(ax_courbe.get_position(), frameon=False)
    t = np.linspace(0, 2 * np.pi, 1000)
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    ax_coeur.fill(x, y, color="red", alpha=0.25)
    ax_coeur.plot(x, y, color="red", linewidth=4)
    ax_coeur.set_xlim(-25, 25)
    ax_coeur.set_ylim(-22, 18)
    ax_coeur.set_aspect("equal")
    ax_coeur.axis("off")

    if fichier:
        fig.savefig(fichier, dpi=150, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    rdv = {
        "Hugo": 100,
        "Marius": -2,
        "Claire": 1000,
        "Léa": -89,
        "Labatut": 300,
        "Tronço": 50,
    }
    dessiner_coeur(rdv, fichier="coeur_rdv.png")
