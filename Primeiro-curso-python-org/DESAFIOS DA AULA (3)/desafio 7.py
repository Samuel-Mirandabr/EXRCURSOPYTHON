# Converte um valor em reais para dólares usando uma cotação fixa.
r = float(input('Quanto de dinheiro você tem na carteira?'))
us = r / 5.27
print ('Com R${}, você pode comprar U${:.2f}'.format (r, us))

