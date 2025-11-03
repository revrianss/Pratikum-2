print ("NIM = 2510931017")
print ("Nama = Revi Febrian")
print ("Kelompok = 4A")
print ("Nama Asisten = Andre Nugraha Akbar")
print (" ")
print ("Selamat Datang di HelloMart")
print ("Berikut Struk Belanja Anda ")
print (" ")
NIM = 2510931017
Total1 = int(str(NIM)[6:9])*1000
print (f"Total Belanja Anda adalah {Total1}")
Member = int(str(NIM)[9:10])

A = "Tunai"
B = "QRIS"
C = "Debit"
print ("Berikut Jenis Pembayaran yang Tersedia : Tunai, QRIS, Debit")
Pembayaran = input ("Silahkan Pilih Jenis Pembayaran Anda : ")
print(" ")

print("Berikut adalah rincian belanja anda :")
print (" ")

Da = 5/100
Db = 10/100
Dc = 15/100
q = 2500
d = 5000

if (Member in range (1, 5) ):
    if (Pembayaran == A ):
        print ('Member Anda Adalah Silver')
        print (f"Anda mendapat Diskon 5% sebesar = Rp {Total1*Da}")
        print (f"Total belanja anda setelah diskon =  {Total1-(Total1*Da)} ")
        print ("Anda Tidak dikenakan Biaya Tambahan karena menggunakan pembayaran Tunai")
        print (f"Total yang harus Anda bayar = Rp. {Total1-(Total1*Da)}")
    elif (Pembayaran == B ):
        print ('MMember Anda Adalah Silver')
        print (f"Anda mendapat Diskon 5% sebesar = Rp {Total1*Da}")
        print (f"Total belanja anda setelah diskon =  {Total1-(Total1*Da)} ")
        print ("Anda Dikenakan Tambahan Biaya Rp.2500 dikarenakan Menggunakan QRIS ")
        print (f"Total yang harus Anda bayar = Rp. {Total1-(Total1*Da) + q}")
    elif (Pembayaran == C ):
        print ('Member Anda Adalah Silver')
        print (f"Anda mendapat Diskon 5% sebesar = Rp {Total1*Da}")
        print (f"Total belanja anda setelah diskon = {Total1-(Total1*Da)} ")
        print ("Anda Dikenakan Tambahan Biaya Rp.5000 dikarenakan Menggunakan Debit ")
        print (f"Total yang harus Anda bayar = Rp. {Total1-(Total1*Da) + d}")
    else:
        print("Pembayaran Tidak Tersedia")
   
elif (Member in range (5, 8) ) :
    if (Pembayaran == A):
        print ('Member anda adalah Gold')
        print (f"Anda mendapat Diskon 10% sebesar = Rp {Total1*Db}")
        print (f"Total belanja anda setelah diskon = {Total1-(Total1*Db)} ")
        print ("Anda Tidak dikenakan Biaya Tambahan karena menggunakan pembayaran Tunai")
        print (F"Total yang harus Anda bayar = Rp. {Total1-(Total1*Db)}")
    elif (Pembayaran == B ):
        print ('Member anda adalah Gold')
        print (f"Anda mendapat Diskon 10% sebesar = Rp {Total1*Db}")
        print (f"Total belanja anda setelah diskon = {Total1-(Total1*Db)} ")
        print ("Anda Dikenakan Tambahan Biaya Rp.2500 dikarenakan Menggunakan QRIS ")
        print (f"Total yang harus Anda bayar = Rp.{Total1-(Total1*Db) + q}")
    elif (Pembayaran == C ):
        print ('Member anda adalah Gold')
        print (f"Anda mendapat Diskon 10% sebesar = Rp {Total1*Db}")
        print (f"Total belanja anda setelah diskon = {Total1-(Total1*Db)} ")
        print ("Anda Dikenakan Tambahan Biaya Rp.5000 dikarenakan Menggunakan Debit ")
        print (f"Total yang harus Anda bayar = Rp. {Total1-(Total1*Db) + d}")
    else:
        print("Pembayaran Tidak Tersedia")
    
elif (Member in range (8, 10) ) :
    if (Pembayaran == A):
      print ('Member anda adalah Platinum')
      print (f"Anda mendapat Diskon 15% sebesar = Rp {Total1*Dc}")
      print (f"Total belanja anda setelah diskon = {Total1-(Total1*Dc)} ")
      print ("Anda Tidak dikenakan Biaya Tambahan karena menggunakan pembayaran Tunai")
      print (F"Total yang harus Anda bayar = Rp.{Total1- (Total1*Dc)}")

    elif (Pembayaran == B ):
        print ('Member anda adalah Platinum')
        print (f"Anda mendapat Diskon 15% sebesar = Rp {Total1*Dc}")
        print (f"Total belanja anda setelah diskon =   {Total1-(Total1*Dc)} ")
        print ("Anda Dikenakan Tambahan Biaya Rp.2500 dikarenakan Menggunakan QRIS ")
        print (f"Total yang harus Anda bayar = Rp. {Total1-(Total1*Dc) + q}")
    elif (Pembayaran == C ):
        print ('Member anda Platinum')
        print (f"Anda mendapat Diskon 15% sebesar = Rp {Total1*Dc}")
        print (f"Total belanja anda setelah diskon =   {Total1-(Total1*Dc)} ")
        print ("Anda Dikenakan Tambahan Biaya Rp.5000 dikarenakan Menggunakan Debit ")
        print (f"Total yang harus Anda bayar =Rp. {Total1-(Total1*Dc) + d}")
    else:
        print("Pembayaran Tidak Tersedia")
    
elif (Member == 0):
    if (Pembayaran == A):
        print ('Anda Bukan Member')
        print (F"Total yang harus Anda bayar = Rp.{Total1}")
    elif (Pembayaran == B ):
        print ('Anda Bukan Member')
        print ("Anda Dikenakan Tambahan Biaya Rp.2500 dikarenakan Menggunakan QRIS ")
        print (f"Total yang harus Anda bayar = Rp.{Total1 + q}")
    elif (Pembayaran == C ):
        print ('Anda Bukan Member')
        print ("Anda Dikenakan Tambahan Biaya Rp.5000 dikarenakan Menggunakan Debit ")
        print (f"Total yang harus Anda bayar = Rp.{Total1 + d}")
    else:
        print("Pembayaran Tidak Tersedia")