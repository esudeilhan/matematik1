

def faktoriyel(sayi):
    sonuc=1
    for i in range(1,sayi+1):
        sonuc=sonuc*i
    return sonuc

def permütasyon(n,r):
    sonuc=faktoriyel(n)/(faktoriyel(n-r))
    print(sonuc)

def alan(h,t):
    sonuc=(t*h)/2
    print(sonuc)

def çevre(r):
    sonuc=3.14*(2*r)
    print(sonuc)

def kombinasyon(n,r):
    sonuc=faktoriyel(n)/(faktoriyel(r)*faktoriyel(n-r))
    print(sonuc)
