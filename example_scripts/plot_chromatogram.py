#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import sys

import pymzml
from pymzml.plot import Factory


def main(mzml_file):
    """
    Plots a chromatogram for the given mzML file. File is saved as
    'chromatogram_<mzml_file>.html'.

    usage:

        ./plot_chromatogram.py <path_to_mzml_file>

    """
    # Read the mzML file
    run = pymzml.run.Reader(mzml_file)
    
    # Create a plot factory
    pf = Factory()
    
    # Add chromatogram data to the plot
    pf.newPlot(
        plotType='chromatogram',
        title='Chromatogram for {0}'.format(os.path.basename(mzml_file))
    )
    
    # Extract data for chromatogram
    for spectrum in run:
        if spectrum.ms_level == 1:  # Only use MS1 spectra for chromatogram
            rt = spectrum.scan_time_in_minutes()
            if rt is not None:
                total_intensity = sum(spectrum.i)
                pf.add(
                    mz=None,
                    i=total_intensity,
                    spec=spectrum,
                    rt=rt
                )
    
    # Generate output filename
    base_name = os.path.splitext(os.path.basename(mzml_file))[0]
    output_file = 'chromatogram_{0}.html'.format(base_name)
    
    # Save the plot
    pf.save(
        filename=output_file,
        mzRange=[0, 2000]  # Default m/z range
    )
    
    print("Chromatogram saved as: {0}".format(output_file))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(main.__doc__)
        exit()
    mzml_file = sys.argv[1]
    main(mzml_file)
