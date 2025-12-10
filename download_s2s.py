#!/usr/bin/env python
import subprocess
from ecmwfapi import ECMWFDataServer

# Output names
GRIB_FILE = "s2s_trial_uvwq.grib"
NC_FILE = "s2s_trial_uvwq.nc"

# Build daily steps to 30 days (0,24,...,720)
step_hours = [str(h) for h in range(24, 24 * 30 + 24, 24)]  # 24,48,...,720
steps = "/".join(step_hours)
# Request dictionary for ECMWF S2S data
req = {
    "class": "s2",
    "dataset": "s2s",
    "date": "2018-03-01/2018-03-05/2018-03-08/2018-03-12/2018-03-15/2018-03-19/2018-03-22/2018-03-26/2018-03-29",
    "expver": "prod",
    "levelist": "200/300/500/700/850/925/1000",
    "levtype": "pl",
    "origin": "ecmf",
    "param": "131/132/133/135", # U,V,Q,OMEGA
    "step": steps,
    "stream": "enfo",
    "time": "00:00:00",
    "type": "cf",
    "area": "30/0/-30/360",
    "grid": "1.0/1.0",
    "target": GRIB_FILE,
}

def main():
    server = ECMWFDataServer()
    server.retrieve(req)  # download GRIB
    # Convert to NetCDF locally; -T handles duplicate validity times
    subprocess.check_call(["grib_to_netcdf", "-T", "-o", NC_FILE, GRIB_FILE])

if __name__ == "__main__":
    main()
