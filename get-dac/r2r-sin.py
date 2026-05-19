import signal_generator as sg
import r2r_dac as r2r
import time as t

amplitude = 1.5
signal_frequency = 10
sampling_frequency = 1000

def main():
    dac = None  
    try:
        dac = r2r.R2R_DAC([16, 20, 21, 25, 26, 17, 27, 22], 3.15, verbose=False)
        
        while True:
            time = t.time_ns() / 10e9
            voltage = sg.get_sin_wave_amplitude(signal_frequency, time) * amplitude
            dac.set_voltage(voltage)
            sg.wait_for_sampling_period(sampling_frequency)
            
    except KeyboardInterrupt:
        print("CTRL + C intercepted, exiting")
    finally:
        if dac:
            dac.deinit()
            print("GPIO cleaned up")
 
if __name__ == "__main__":
    main()