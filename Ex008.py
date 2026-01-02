#Ex008

value = float(input( "Digite um valor em metros: "))

km = value / 1000
hm = value / 100
dam = value / 10
dm = value * 10
cm = value * 100
mm = value * 1000

print (f"A medida {value}metros corresponde a:")
print(f'{km}km')
print(f'{hm}hm')
print(f'{dam}dam')
print(f'{dm}dm')
print(f'{cm}cm')
print(f'{mm}mm')