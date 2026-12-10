import pandas as pd

def hitung_maut (data, sifat, bobot):
    """Hitung utilitas (u), utilitas terbobot (w*u), dan nilai akhir Vi"""
    mn, mx = data.min(), data.max()
    rentang = (mx - mn).replace(0, 1)  # untuk hindari pembagian nol
    u = pd.DataFrame(index=data.index)
    for c in data.columns:
        if sifat[c] == "Benefit":
            u[c] = (data[c] - mn[c]) / rentang[c]  # rumus: (x - min)/(max - min)
        else:
            u[c] = (mx[c] - data[c]) / rentang[c]  # rumus: (max - x)/(max - min)
    wu = u * pd.Series(bobot)   # u x bobot
    vi = wu.sum(axis=1)   # Vi = jumlah (w x u)
    return u, wu, vi