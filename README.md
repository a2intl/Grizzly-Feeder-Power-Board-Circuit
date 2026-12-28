# Grizzly-Feeder-Power-Board-Circuit
Grizzly Easy Feeder model T33295 power board circuit, part number P0826062, J011238-1, SUT-19522, v 94-V0

I was helping a friend fix his Grizzly Easy Feeder and his power board had a blown Viper22 voltage
regulator chip so none of the display or buttons were working (and so the whole thing was not working).
This feeder is apparently a rebranded Co-Matic DC70, so these schematics may be useful for the power
board in that product too.

Took some photos, reverse-engineered it in https://pcbtracer.com , schematic-diagrammed it in KiCad, 
and with some effort and guessing at zener diode values got it simulating in ngspice, and 
given the paucity of information about this board anywhere on the internet, thought it would be good to 
share this publicly.

All copyrights, patents, and other intellectual property for the original board and product are, of course, 
held by Grizzly Industrial, and no infringement on their intellectual property is intended or implied.

Making this reverse-engineering available for individuals and businesses to be able to diagnose and repair 
their product is allowed by the Fair Use doctrines of U.S. and international Copyright law, and other rights
under the U.S. Defend Trade Secrets Act and other similar international laws. No warranty is expressed or implied, 
use at your own risk. 

For your safety, make sure to discharge the large 1000µF capacitors with a sufficiently-large resistor 
(~1kΩ, >5W, >5sec, >350V) after disconnection, to avoid shock from the high voltages that are present when 
connected to mains voltage and for a significant time (>10 minutes) after disconnection. Use extreme caution if it
is necessary to probe or handle a board with live mains voltages, which can be >310V on this board.

## Screenshots


* pcbtracer.com photo/diagram

![pcbtracer photo/diagram](screenshots/pcbtracer.png)

* KiCad circuit

![KiCad Circuit](screenshots/kicad.png)

* KiCad ngspice

![KiCad Spice](screenshots/spice.png)

