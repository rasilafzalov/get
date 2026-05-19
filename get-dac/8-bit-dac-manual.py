import RPi.GPIO as GPIO


dac_bits = [16, 20, 21, 25, 26, 17, 27, 22]  # bits

dynamic_range = 3.149  # max voltage


GPIO.setmode(GPIO.BCM)
GPIO.setup(dac_bits, GPIO.OUT, initial=0)


# functions

def voltage_to_number(voltage):
    if not (0.0 <= voltage <= dynamic_range):
            print(f"Напряжение выходит за динамический диапазон ЦАП (0.00 - {dynamic_range:.2f} В)")
            print("Устанавливаем 0.0 В")
            return 0
    return int(voltage / dynamic_range * 255)


#  WORK start
def number_to_dac(number):

    bits = [int(bit) for bit in bin(number)[2:].zfill(8)]
    GPIO.output(dac_bits, bits)
    
    voltage = number / 255 * dynamic_range
    print(f"Число на вход ЦАП: {number}, биты: ")
    print(bits)
    print("\n")

# WORK FIN


try:
    while True:
        try:
            voltage = float(input("Введите напряжение в Вольтах: "))
            number = voltage_to_number(voltage)
            number_to_dac(number)
        except ValueError:
            print("Вы ввели не число. Попробуйте еще раз\n")

finally:
    GPIO.output(dac_bits, 0)
    GPIO.cleanup()