#Julieta Yañez

cliente = input("Ingrese su tipo de cliente: ")
consumo = float(input("Ingrese su consumo: "))

cargo_fijo = 7000
costo_metro = 200

bonificacion = 0
recargo = 0

match cliente:
    case 'residencial':
        if consumo < 30:
            bonificacion = 0.10
        elif consumo > 80:
            recargo = 0.15

    case 'comercial':
        if consumo > 300:
            bonificacion = 0.12
        elif consumo > 150:
            bonificacion = 0.08
        elif consumo < 50:
            recargo = 0.05

    case 'industrial':
        if consumo > 1000:
            bonificacion = 0.30
        elif consumo > 500:
            bonificacion = 0.20
        elif consumo < 200:
            recargo = 0.10

subtotal = consumo * costo_metro
precio_total = subtotal * (1 - bonificacion + recargo)

#bonificación adicional
if cliente == 'residencial' and precio_total < 35000:
    bonificacion += 0.05
    precio_total = subtotal * (1 - bonificacion + recargo) 

iva = 0.21 * (cargo_fijo + precio_total)    
precio_final = cargo_fijo + precio_total + iva

print(f"El subtotal de consumo es: {subtotal}")
print(f"Las bonificaciones son: {bonificacion}")
print(f"Los recargos son: {recargo}")
print(f"El subtotal con bonificaciones y recargos es: {precio_total}")
print(f"El IVA aplicado es: {iva}")
print(f"El precio final a pagar es de: {precio_final}")