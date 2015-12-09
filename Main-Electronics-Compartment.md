# Main Electronics Compartment

The main electronics compartment contains the Propeller micro-controller, orientation sensor, lights, voltage regulators, and 4 motor controllers. The Propeller Chip receives commands from the host computer and generates servo signals for the motor controllers. The Propeller Chip is a 32-bit, 8-core micro-controller programed in an OOP like language called SPIN. This micro-controller was chosen because of my familiarity with the platform and its versatility. There is no dedicated hardware for things like PWM or serial interfaces, rather this is emulated with software. This allows for a very streamlined system to built, without any extraneous functionality taking up resources. The multicore-core design also allows for future expansion and more processing power for complicated tasks. 

The motor controller model used is the HB-25, from Parallax, Inc. These are overkill for this project, considering that each controller can handle up to 25 amps and the motors only draw 5 at most. However they were purchased with the intent of being used for later projects that may require more power. Right now they work well as an off-the-shelf solution for rapid prototyping. The only downside to these controllers is their size.

![](https://github.com/Kristian-Charboneau/KARR/raw/master/Documentation/Images/Main%20Electronics.jpg)

Three 3-Watt leds are used for illumination, supplementing the camera's built-in lights. A variable output step-down voltage regulator is used to power the leds. This allows for manual dimming using the regulator's built in potentiometer that governs the voltage output. The LEDs are glued onto a piece of aluminum. This aluminum serves two purposes: secure the LEDs to the tray, and act as a heat-sink. Without a proper heat-sink the LEDs can overheat, causing damage to themselves or other components in the hull.

