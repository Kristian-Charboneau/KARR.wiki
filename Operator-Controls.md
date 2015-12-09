# Operator Controls

The operator controls consist of a laptop, Logitech F310 gamepad, and portable tv. The laptop (running Linux or OS X, though Windows may work with a little modification) runs a python program, referred to as the "Operator Console", responsible for taking the gamepad input, processing it, and sending movement data to the micro-controller. It uses PyGame to read the gamepad and PySerial to send data to the micro-controller.

