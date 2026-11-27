# string ve ya str tip
#name = "Qenire"
#surname = input ("soyasinizi yazin :")
#print (name , surname)
#print (name [0])
#print (name [1])
#print (name [2])
#print (name [3])
#print (name [4])

#print (name [-1])
#print (name [-2])
#print (name [-3])
#print (name [-4])
#print (name [-5])
#print (len(name))
# slicing --> [baslanginc : son : addim ]

text = "Python programming language"
#print (text[0:5])
#print (text[:6])

#print (text[::]) # print (text) ile eynidir 
#print (text[::-1]) 
#print (text[::2])
#print (text[7:18])
#print (text[19:26])
#print (text[7:18])
#print (text[19:])
# string methods 


# 1.upper () --> butun herisler boyuk yazilir 
#print ("baki" .upper())

# 2. lower() --> butun herifler kicik yazilir 
#print ("Kitab".lower())

# 3. title () --> her sozun yalniz ilk herifi boyuk 
#print ("Kitab".title())


# 4. strip() --> strinn-in kenar bosluqlarini silir
#print("Qenire")
#print("Qenire".strip())

# 5.cout(x) --> string-de x-in nece defe tekrarlandigini 
#print (text.cout ("a"))
#print (text.cout ("p"))

# 6. replace(a,b) --> a-ni b ile evez edir 


# 7. isalpha yalniz herifleri yoxlayir
ad = input ("Adini yaz:")
print (ad.isalpha())


# 7.isuppre()--> Metnin butun heriflerin boyuk olub-olmadigini yoxlayir True ve ya False qaytarir
print(PYTHON.isuppre())
print(text.isupper())

# 8.islower()--> Metnin butun heriflerin kicik olub-olmadigini yoxlayir True ve ya False qaytarir
print(PYTHON.isuppre())
print(text.isupper())

# 9. --> startswith  Metnin verilmis metinle baslayib baslamadigini yoxlayir True ve ya False qaytarir
metn = "Python programlasdirma dili"
print(metn.startswith("python"))
print(metn.startswith(("python",PYtHoN "python")))


# 10. endswith   --> Metnin verilmis metinle bitib bitmediyini yoxlayir True ve ya False qaytarir
metn1 = "Qenire gozeldir"
print (metn1.endswith("dir"))
print(metn.endswith(("dur","dür","dır","dir")))

# 11. join --> siyahi daxilindeki metinleri tek bir metin halinda yazir True ve ya False qaytarir
sozler = ["python", "programlasdirma","dili",'oyrenirem']
cumle = ","join(sozler)
print(cumle)

# 12.istigit() --> Metnin yalniz reqemlerden ibaret olub-olmadigini yoxlayir True ve ya False qaytarir
print("0111".isdigit())
print("011sh".isdigit())
print("011 1".isdigit())

# 13.isalpha --> Metnin yalniz heriflerden  ibaret olub-olmadigini yoxlayir True ve ya False qaytarir
ad = input("Adini yaz":)
print(ad.isdigit)