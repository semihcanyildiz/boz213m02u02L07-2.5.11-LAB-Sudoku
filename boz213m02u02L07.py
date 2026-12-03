#m02u02L07
# Argüman olarak aktarılan bir listenin '1'den '9'a kadar dokuz basamak içerip içermediğini kontrol eden fonksiyon.
def checkset(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]

# Sudoku'yu temsil eden satırların bir listesi.
rows = []
for r in range(9):
    satir = input("Satır #" + str(r + 1) + ": ")
    rows.append(satir)

ok = True

# Tüm satırların doğru olup olmadığını kontrol edin.
for r in range(9):
    if not checkset(rows[r]):
        ok = False
        break

# Tüm sütunların doğru olup olmadığını kontrol edin.
if ok:
    for c in range(9):
        sutun = ""
        for r in range(9):
            sutun = sutun + rows[r][c]
        if not checkset(sutun):
            ok = False
            break

# Tüm alt karelerin (3x3) doğru olup olmadığını kontrol edin.
if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            kare = rows[r][c:c+3] + rows[r+1][c:c+3] + rows[r+2][c:c+3]
            if not checkset(kare):
                ok = False
                break
        if not ok:
            break

# Son kararı döndür.
if ok:
    print("Evet")
else:
    print("Hayır")
