source_*.txt: photon arrival time in seconds since the start of the observation and energy in keV, 3 to 30 keV, within 45 arcsec of the source, one file per NuSTAR module.
field_*.txt: arrival times more than 180 arcsec away from the source, only around the three bursts, as a check.
analyze.py: needs numpy, prints the numbers used in the entry.
