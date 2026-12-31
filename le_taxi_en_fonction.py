def prix_course(compteur, heure):
    if  compteur >= 0 and (heure <= 23 and heure >= 0):
        if heure >= 20 or heure <= 5:
            compteur *= 1.5
        return compteur

assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0