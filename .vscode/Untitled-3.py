hrg1=int(input("harga barang:"))
hrg2=int(input("harga barang:"))
totalp=hrg1+hrg2
print(totalp)
if totalp>100:
    hslakhir=totalp*95/100
    print("uang yang harus dibayar adalah",int(hslakhir))
