setoran1 = int(input("Masukkan setoran pertama:   "))
setoran2 = int(input("Masukkan setoran kedua:   "))
setoran3 = int(input("Masukkan setoran ketiga:   "))

if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
 print("Input tidak valid")
else: 
 total = setoran1 + setoran2 + setoran3
 
print("Total Koperasi selama seminggu: ", total )

if total < 300000:
 print("Rendah")
elif total <= 600000:
 print("Sedang")
else :
  total > 600000
  print("Tinggi")

