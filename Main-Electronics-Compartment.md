# Main Electronics Compartment

The main electronics compartment contains the Propeller micro-controller, orientation sensor, lights, voltage regulators, and 4 motor controllers. The Propeller Chip receives commands from the host computer and generates servo signals for the motor controllers. The motor controller model used is the HB-25, from Parallax, Inc. These are overkill for this project, considering that each controller can handle up to 25 amps and the motors only draw 5 at most.

![](https://github.com/Kristian-Charboneau/KARR/raw/master/Documentation/Images/Main%20Electronics.jpg)

Three 3-Watt leds are used for illumination, supplementing the camera's built-in lights. A variable output step-down voltage regulator is used to power the leds. This allows for manual dimming using the regulator's built in potentiometer that governs the voltage output.

