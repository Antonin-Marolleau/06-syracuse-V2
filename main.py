''' Ce code utilise le code de @Antonin-Marolleau dans son intégralité
# et est soumis aux restrictions du
# plagiat sur @Antonin-Marolleau dans son intégralité ainsi
# que du copyright ©2024-2025 pour son
# auteur @Antonin-Marolleau
 Il suit le modèle de @Daniel-Courivaud
'''

# imports
from plotly.graph_objects import Scatter, Figure

### NE PAS MODIFIER ###
def syr_plot(lsyr):
    """
    aa
    """
    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({  'layout':   { 'title': {'text': title},
                                'xaxis': {'title': {'text':"x"}},
                                'yaxis': {'title': {'text':"y"}},
                                }
                }
    )

    x = list(range(len(lsyr))) #askip faut le corriger
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color = "blue")
    fig.add_trace(t)
    fig.show()
    # fig.write_html('fig.html', include_plotlyjs='cdn')
#######################

def syracuse_l(n):
    """retourne la suite de Syracuse de source n

    Args:
        n (int): la source de la suite

    Returns:
        list: la suite de Syracuse de source n
    """

    # votre code ici

    l = [ ]

    if n==1:
        return 1
    while n != 1:
        l.append(n)
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1

    l.append(n)



    return l




def temps_de_vol(l):
    """Retourne le temps de vol d'une suite de Syracuse

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: le temps de vol
    """

    # votre code ici

    return len(l) - 1

def temps_de_vol_en_altitude(l):
    """Retourne le temps de vol en altitude d'une suite de Syracuse

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: le temps de vol en altitude
    """
    a = 1
    while a < len(l) and l[a] > l[0]:
        a += 1
    return a - 1


def altitude_maximale(l):
    """retourne l'altitude maximale d'une suite de Syracuse

    Args:
        l (list): la suite de Syracuse

    Returns:
        int: l'altitude maximale
    """

    # votre code ici

    return max(l)


#### Fonction principale


def main():
    """
    le main
    """

    lsyr = syracuse_l(15)
    syr_plot(lsyr)
    print(temps_de_vol(lsyr))
    print(temps_de_vol_en_altitude(lsyr))
    print(altitude_maximale(lsyr))



if __name__ == "__main__":
    main()
