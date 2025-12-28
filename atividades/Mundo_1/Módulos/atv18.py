import math

ang = float(input('Digite um angulo:'))

cos = math.cos(math.radians(ang))
sen = math.sin(math.radians(ang))
tang = math.tan(math.radians(ang))

print('o cosseno de {} é {:.2f}\n o seno de {} é {:.2f}\n a tangente de {} é {:.2f}'.format(ang,cos,ang,sen,ang,tang))