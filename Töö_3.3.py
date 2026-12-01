print("*** Arvu uurimine ***")
print()
while True:   #lisasin :
    try:
        arv = abs(int(input("Sisesta täisarv => "))) # lisasin ) ,sest muidu ei lõpeks kood
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:  #eemaldasin "
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0 #eemaldasin =
    while b > 0:
        number = b % 10  #lisasin %
        summa += number # eemaldasin =+ ja lisasin += , muidu oleks valem vale
        if number > suurim: #eemaldasin < ja lisasin >
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa) #lisasin koma, muidu ei printiks see summat
    print("Suurim number:", suurim)
    b = arv   #lisasin b = arv sest muidu see 
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10 #lisasin /
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:  #eemaldasin = "arv": ja lisasin == arv:
        print("Arv on palindroom")  #lisasin "
    else:    #lisasin :
        print("Arv ei ole palindroom")