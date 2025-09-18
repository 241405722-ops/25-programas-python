#programa25
#paloma_guadalupe_cibrian_ramos
from importlib import invalidate_caches
costo_base=float(input("ingresa el costo base del envio"))
peso=float(input("ingresa el peso del paquete en kilos"))
costo_por_kilos=20.0
subtotal=costo_base+(peso*costo_por_kilos)
iva=subtotal*0.16
total=subtotal+iva
print("resultado")
print("total es",total)
print("fin del programa")