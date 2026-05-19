
import signal_generator as sg
from mcp4725_driver import MCP4725
import time as t

amplitude = 1.2
signal_frequency = 20
sampling_frequency = 1000

def main():
    dac = None
    try:

        dac = MCP4725(dynamic_range=4.22, verbose=True)
        
        while True:
            time_sec = t.time_ns() / 10e9
            voltage = sg.get_sin_wave_amplitude(signal_frequency, time_sec) * amplitude
            dac.set_voltage(voltage)
            sg.wait_for_sampling_period(sampling_frequency)
            
    except KeyboardInterrupt:
        print("CTRL + C intercepted, exiting")
    finally:
        if dac:
            dac.deinit()
            print("I2C bus closed, GPIO cleaned up")

if __name__ == "__main__":
    main()