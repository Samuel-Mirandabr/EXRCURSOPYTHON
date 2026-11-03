# Calcula a hipotenusa de um triângulo retângulo.
import math
cateto1 = float(input('Digite o comprimeto, em metros, do cateto oposto:'))
cateto2 = float(input('Digite o comprimento, em metros, do cateto adjacente:'))
hipotenusa = (cateto1 ** 2) + (cateto2 ** 2)
hipotenusa_final = math.sqrt (hipotenusa)
print ('A hipotenusa desse triângulo retângulo é proximo á {:.1f}m²'.format (hipotenusa_final))
