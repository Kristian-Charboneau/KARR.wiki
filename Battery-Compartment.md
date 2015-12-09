# Battery Compartment

The battery compartment houses the battery and related power circuitry. The battery used is a 3S 50C LiPo battery. This was chosen for it's relatively low weight to energy-density ratio and current output characteristics. The battery's balance cable is connected to a voltage monitor. This monitor produces a loud alarm when the battery voltage gets below a certain threshold, which helps prevent over-use of the battery. An automatic-reset automotive fuse is used to protect the system, especially the battery, in case of a short circuit. 

One of the challenges of building a water-tight system is how to conveniently turn that system on and off. To accomplish this KARR uses a magnetic switch system. An Adafruit push-button power switch breakout is used to monitor a magnetic switch. When a magnet is placed near the switch it triggers the breakout which energizes the coil on a 60 amp automotive relay. This relay then provides power to the rest of the system. This setup allows KARR to be turned on and off without opening up the water-tight container.

