print('no1')
def numbers(son1: int,son2: int,son3: int)->float:
    average=(son1+son2+son3)/3
    return average

1,2,3==int(input("1-sonni kiriting")),int(input("2-sonni kiriting")),int(input("3-sonni kiriting"))

print(numbers(1,2,3))

print('no2')
def reverse_text(text: str) -> str:
    
    return text[::-1]
print(reverse_text("Shahlo, Behruz, Islom, Otabek, Azizbek, Anvar, Sevara"))

print('no3')
list1=[32,34,54,62,21,90,103,38]
eng_kottasi=list1[0]
for kotta in list1:
    if kotta>=eng_kottasi:
        eng_kottasi=kotta

print(eng_kottasi)


print('no4')
def ism_sorash():
    print(Ism = input("Ismingizni kiriting: "))
    print(yosh = input("Yoshingizni kiriting: "))
    print(f"Salom, {Ism}! Siz {yosh} yoshdasiz.")
