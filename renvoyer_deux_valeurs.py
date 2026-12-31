# example calculation(12, 5)

def calculation(x, y):
    # calcule de somme
    somme = x + y
    
    # calcule de difference
    diff = x - y

    return (somme, diff)

assert calculation(12, 5) == (17, 7)
assert calculation(5, 12) == (17, -7)