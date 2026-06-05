
#Paso 1: Definir el valor actual del euro y dolar con respecto al peso mexicano
tipo_cambio_eur_a_mxn = 23.70
tipo_cambio_usd_a_mxn = 20.75

#Paso 2 : Solicitar al usuario el tipo de conversion( euro a mex y dolar a mex
tipo_conversion = input ("Ingrese la moneda origen para la conversion (EUR/USD): ")

#Paso 3 : Solicitar la usuario el monto a convertir
monto_a_convertir = float(input("Ingrese el monto a convertir: "))

#Paso 4 : Realizar la conversion utilizando el tipo de camnbio correspondiente

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversion de EUR a MXN es: ", resultado)
elif tipo_conversion .upper() =="USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversion de USD a MSX es: ", resultado)
else:
    print("No está disponible este tipo de conversion actualmente")