# Map Alıştırmalar
# Alıştırma 1: math modülünü kullanarak verilen listenin karekökünü hesaplayan fonksiyon yazınız.

numbers = [9, 16, 25, 36, 144]

square_roots = map(lambda x: x**0.5, numbers)

print(f"Square roots are:", list(square_roots))