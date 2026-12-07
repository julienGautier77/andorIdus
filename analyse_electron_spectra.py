import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import imageio
import easygui
from scipy.interpolate import interp1d
import scipy.signal
from scipy.integrate import simpson as simps

#from espec_analysis_cv.Analysis_code_functions import *
import Analysis_code_functions as acf

# Reading in the data from the Calibration file for the High Energy Screen
# calibration_data_high = acf.load_calibration_file(easygui.fileopenbox(msg = 'Select the calibration data file for the HES', title = 'Select the calibration data file to carry out the analysis for the High Energy part of the screen', default = '.txt'))

# # Reading in, made faster
# calibration_file_high_add = r"C:\Users\chait\Code\calibration_data_20240830_175236_for7May24.txt"
# # Reading in the data from the Calibration file for the High Energy Screen
# calibration_data_high = acf.load_calibration_file(calibration_file_high_add)

# # Extracting the corners of the Lanex in the image
# corners_TL_high = [calibration_data_high['Corner_TL_x'], calibration_data_high['Corner_TL_y']]
# corners_TR_high = [calibration_data_high['Corner_TR_x'], calibration_data_high['Corner_TR_y']]
# corners_BR_high = [calibration_data_high['Corner_BR_x'], calibration_data_high['Corner_BR_y']]
# corners_BL_high = [calibration_data_high['Corner_BL_x'], calibration_data_high['Corner_BL_y']]

# # Calculate the points for the projective transformation of each image
# source_pts_high, destin_pts_high, maxWid_high, maxLen_high = acf.input_for_proj_mat(corners_TL_high, corners_TR_high, corners_BR_high, corners_BL_high)

# # Reading in the particle tracking data file
# distance_energy_calibration_file_address_high = calibration_data_high['Distance to Energy Calibration File']
# ds_dE_data_high = np.loadtxt(distance_energy_calibration_file_address_high)

# # Extract the first, second, and third columns
# energy_high = ds_dE_data_high[:, 0]
# distance_high = -ds_dE_data_high[:, 2]
# # ds_dE = -ds_dE_data[:, 1]

# # Create an interpolation function for the energy distance conversion
# energy_interpolator_high = interp1d(distance_high, energy_high, kind='linear', fill_value='extrapolate')

# # Calculate the derivative of energy with respect to distance
# dE_ds_high = np.gradient(energy_high, distance_high)

# # Create the interpolator for the charge conservation calculations
# dE_ds_interpolator_high = interp1d(distance_high, dE_ds_high, kind='slinear')  # Try to make it smoother

# # Calculate the projective transform matrix
# projmat_high = acf.calc_perspective_transform_matrix(source_pts_high, destin_pts_high)

# # Extracting the other calibration related quantities
# pixel2mm_high = calibration_data_high['Average pixel to mm conversion ratio']
# screen_to_axis_distance_mm_high = calibration_data_high['The distance of the Lanex to the laser beam axis along the screen axis (mm)']
# average_distance_covered_high = calibration_data_high['Average Distance Covered']
# energy_partition_high = calibration_data_high['Energy partition used for background and divergence calculations (MeV)']

# #-------------------------------------------------------------------------#

# # Reading in, made faster
# calibration_file_low_add = r"C:\Users\APPLI\Documents\ER April24\Calibration_data\2024-04-30\calibration_data_20240612_132800.txt"
# # Reading in the data from the Calibration file for the High Energy Screen
# calibration_data_low = acf.load_calibration_file(calibration_file_low_add)


# # Reading in the data from the Calibration file for the Low Energy Screen
# # calibration_data_low = acf.load_calibration_file(easygui.fileopenbox(msg = 'Select the calibration data file for the LES', title = 'Select the calibration data file to carry out the analysis for the Low Energy part of the screen', default = '.txt'))

# # Extracting the corners of the Lanex in the image
# corners_TL_low = [calibration_data_low['Corner_TL_x'], calibration_data_low['Corner_TL_y']]
# corners_TR_low = [calibration_data_low['Corner_TR_x'], calibration_data_low['Corner_TR_y']]
# corners_BR_low = [calibration_data_low['Corner_BR_x'], calibration_data_low['Corner_BR_y']]
# corners_BL_low = [calibration_data_low['Corner_BL_x'], calibration_data_low['Corner_BL_y']]

# # Calculate the points for the projective transformation of each image
# source_pts_low, destin_pts_low, maxWid_low, maxLen_low = acf.input_for_proj_mat(corners_TL_low, corners_TR_low, corners_BR_low, corners_BL_low)

# # Reading in the particle tracking data file
# distance_energy_calibration_file_address_low = calibration_data_low['Distance to Energy Calibration File']
# ds_dE_data_low = np.loadtxt(distance_energy_calibration_file_address_low)

# # Extract the first, second, and third columns
# energy_low = ds_dE_data_low[:, 0]
# distance_low = -ds_dE_data_low[:, 2]
# # ds_dE = -ds_dE_data[:, 1]

# # Create an interpolation function for the energy distance conversion
# energy_interpolator_low = interp1d(distance_low, energy_low, kind='linear', fill_value='extrapolate')

# # Calculate the derivative of energy with respect to distance
# dE_ds_low = np.gradient(energy_low, distance_low)

# # Create the interpolator for the charge conservation calculations
# dE_ds_interpolator_low = interp1d(distance_low, dE_ds_low, kind='slinear')  # Try to make it smoother

# # Calculate the projective transform matrix
# projmat_low = acf.calc_perspective_transform_matrix(source_pts_low, destin_pts_low)

# # Extracting the other calibration related quantities
# pixel2mm_low = calibration_data_low['Average pixel to mm conversion ratio']
# screen_to_axis_distance_mm_low = calibration_data_low['The distance of the Lanex to the laser beam axis along the screen axis (mm)']
# average_distance_covered_low = calibration_data_low['Average Distance Covered']
# energy_partition_low = calibration_data_low['Energy partition used for background and divergence calculations (MeV)']

#-------------------------------------------------------------------------#

# Reading in the data from the Calibration file
# calibration_data = acf.load_calibration_file(easygui.fileopenbox(msg = 'Select the calibration data file', title = 'Select the calibration data file to carry out the analysis', default = '.txt'))
calibration_data = acf.load_calibration_file(r"C:\Users\UPX\Desktop\APPLI-Med_Oct_24\E-Spec\Calib_files\21-10-24\calibration_data_20241021_132919.txt")

# Extracting the corners of the Lanex in the image
corners_TL = [calibration_data['Corner_TL_x'], calibration_data['Corner_TL_y']]
corners_TR = [calibration_data['Corner_TR_x'], calibration_data['Corner_TR_y']]
corners_BR = [calibration_data['Corner_BR_x'], calibration_data['Corner_BR_y']]
corners_BL = [calibration_data['Corner_BL_x'], calibration_data['Corner_BL_y']]

# Calculate the points for the projective transformation of each image
source_pts, destin_pts, maxWid, maxLen = acf.input_for_proj_mat(corners_TL, corners_TR, corners_BR, corners_BL)
# Reading in the particle tracking data file
distance_energy_calibration_file_address = calibration_data['Distance to Energy Calibration File']
ds_dE_data = np.loadtxt(distance_energy_calibration_file_address)

# Extract the first, second, and third columns
energy = ds_dE_data[:, 0]
distance = -ds_dE_data[:, 2]
# ds_dE = -ds_dE_data[:, 1]

# Create an interpolation function for the energy distance conversion
energy_interpolator = interp1d(distance, energy, kind='linear', fill_value='extrapolate')

# Calculate the derivative of energy with respect to distance
dE_ds = np.gradient(energy, distance)

# Create the interpolator for the charge conservation calculations
dE_ds_interpolator = interp1d(distance, dE_ds, kind='slinear')  # Try to make it smoother

# Calculate the projective transform matrix
projmat = acf.calc_perspective_transform_matrix(source_pts, destin_pts)

# Extracting the other calibration related qualsntities
pixel2mm = calibration_data['Average pixel to mm conversion ratio']
screen_to_axis_distance_mm = calibration_data['The distance of the Lanex to the laser beam axis along the screen axis (mm)']
average_distance_covered = calibration_data['Average Distance Covered']
energy_partition = calibration_data['Energy partition used for background and divergence calculations (MeV)']

#-------------------------------------------------------------------------#

# # Directory containing the images
# directory = input("Enter the address of the folder containing the images you want analzed: ")

# # Iterate over each file in the directory
# for filename in os.listdir(directory):
#     if filename.endswith(".TIFF"):  # Check if the file is a TIFF image
#         filepath = os.path.join(directory, filename)
#         print("Processing file:", filepath)  # Add this line for debugging the file paths
        
#         # Read the image
#         espec_img = imageio.imread(filepath)
#         acf.process_image(espec_img, maxWid, maxLen, projmat = projmat, 
#                         pixel2mm = pixel2mm, 
#                         screen_to_axis_distance = screen_to_axis_distance_mm, 
#                         dE_ds_interpolator = dE_ds_interpolator,
#                         average_distance_covered = average_distance_covered, 
#                         energy_interpolator = energy_interpolator, 
#                         energy_partition = energy_partition, 
#                         ROI_selection_percent = 0.68, 
#                         fine_cut_flag = True, 
#                         bg_flag = True, 
#                         PT_flag = True, 
#                         norm_flag = False)

#-------------------------------------------------------------------------#

# Use easygui to select the exact files you want to analyze
files = easygui.fileopenbox(msg = 'Select image files for analysis', title = 'Select image files (TIFF) for analysis', default = '.TIFF', multiple=True)

# Check if files were selected
if files:
    # Initialize variables to store accumulated energy spectrum
    averaged_energy_spectrum = None
    energy_range = None
    energy_spectra = []

    # Iterate over each selected file
    for filepath in files:
        print("Processing file:", filepath)  # Add this line for debugging the file paths
        
        # Read the image
        espec_img = imageio.imread(filepath)
        energy_spectrum, energy_range, int_dis, screen_pos_mm = acf.process_image(espec_img, maxWid, maxLen, projmat = projmat, 
                                                        pixel2mm = pixel2mm, 
                                                        screen_to_axis_distance = screen_to_axis_distance_mm, 
                                                        dE_ds_interpolator = dE_ds_interpolator,
                                                        average_distance_covered = average_distance_covered, 
                                                        energy_interpolator = energy_interpolator, 
                                                        energy_partition = energy_partition, 
                                                        ROI_selection_percent = 0.65, 
                                                        fine_cut_flag = True, 
                                                        bg_flag = True, 
                                                        PT_flag = True, 
                                                        norm_flag = False,
                                                        plot_flag = False)
        
        # Accumulate the energy spectrum
        energy_spectra.append(energy_spectrum)

    # Calculate the averaged spectrum and standard deviation
    averaged_energy_spectrum = np.mean(energy_spectra, axis=0)
    std_dev_energy_spectrum = np.std(energy_spectra, axis=0)

    # Calculate the area of the energy spectrum for energies higher than 50 MeV
    mask = energy_range > 50
    area_vhee = simps(averaged_energy_spectrum[mask], x=energy_range[mask][::-1]) # reverse the array to integrate from low to high energies
    std_dev_vhee = simps(std_dev_energy_spectrum[mask], x=energy_range[mask][::-1]) # reverse the array to integrate from low to high energies
    
    # Plot the averaged energy spectrum with error bars
    plt.figure(figsize=(10, 6))  # Set the figure size for better readability
    plt.fill_between(energy_range, averaged_energy_spectrum - std_dev_energy_spectrum, averaged_energy_spectrum + std_dev_energy_spectrum, color='lightblue', alpha=0.75)
    plt.plot(energy_range, averaged_energy_spectrum, color='black', linestyle='-')
    plt.text(50, 0.9*np.max(averaged_energy_spectrum), f'Counts in VHEE range (> 50 MeV): {area_vhee:.2e} +/- {std_dev_vhee:.2e}', fontsize=12)
    
    plt.xlabel('Energy (MeV)', fontsize=14)
    plt.ylabel('Counts', fontsize=14)
    plt.title('Averaged Energy Spectrum with Standard Deviation', fontsize=16)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tick_params(axis='both', which='major', labelsize=12)
    plt.tick_params(axis='both', which='minor', labelsize=10)
    plt.legend()
    plt.tight_layout()
    plt.show()

    # Get the output file name from the user
    output_file_name = input("Enter the name of the output file (without extension): ") + '.txt'

    # Combine the x and y data into a single 2D array
    data_to_save = np.column_stack((energy_range, averaged_energy_spectrum))

    # Save the data to a .txt file
    np.savetxt(output_file_name, data_to_save, header='Energy Range HE\tAveraged Energy Spectra HE', fmt='%.6e', delimiter='\t')
    # Add a 3rd column for the VHEE range
    with open(output_file_name, 'a') as f:
        f.write(f'\n\nCounts in VHEE range (> 50 MeV): {area_vhee:.2e} +/- {std_dev_vhee:.2e}')

    print(f"Data saved to {output_file_name}")
#-------------------------------------------------------------------------#

# # Select the Images of the HE part of the Lanex to be Analysed
# files_HE = easygui.fileopenbox(msg = 'Select HE image files for analysis', title = 'Select HE image files (TIFF) for analysis', default = '.TIFF', multiple=True)

# # Select the Images of the LE part of the Lanex to be Analysed
# files_LE = easygui.fileopenbox(msg = 'Select LE image files for analysis', title = 'Select LE image files (TIFF) for analysis', default = '.TIFF', multiple=True)

# # Check if files were selected
# if files_HE and files_LE:
#     # Initialize variables to store energy spectrum
#     HE_energy_spectrum = []
#     LE_energy_spectrum = []

#     # Storing the range of energies analysed in the different sections of the Lanex
#     energy_range_HE = None
#     energy_range_LE = None

#     # Variables to save the averages in
#     averaged_energy_spectra_HE = []
#     averaged_energy_spectra_LE = []

#     # Plotting counters
#     plot_counter_HE = 1
#     plot_counter_LE = 1

#     # Iterate over each selected file for HE
#     for filepath in files_HE:
#         # Add this line for debugging the file paths
#         print("Processing file (HE):", filepath)

#         # Read the image
#         espec_img = imageio.imread(filepath)
#         energy_spectrum, energy_range_HE, int_dis_HE, screen_pos_mm_HE = acf.process_image(espec_img, maxWid_high, maxLen_high, projmat=projmat_high,
#                                                              pixel2mm=pixel2mm_high,
#                                                              screen_to_axis_distance=screen_to_axis_distance_mm_high,
#                                                              dE_ds_interpolator=dE_ds_interpolator_high,
#                                                              average_distance_covered=average_distance_covered_high,
#                                                              energy_interpolator=energy_interpolator_high,
#                                                              energy_partition=energy_partition_high,
#                                                              ROI_selection_percent=0.65,
#                                                              fine_cut_flag=True,
#                                                              bg_flag=True,
#                                                              PT_flag=True,
#                                                              norm_flag=False,
#                                                              plot_flag=False,
#                                                              cam_flag='H')

#         # Accumulate the energy spectrum
#         HE_energy_spectrum.append(energy_spectrum)

#         # Plot the intensity distributions from the post_PT_image and see what the matching parameter is
#         plt.figure(plot_counter_HE)
#         plt.plot(screen_pos_mm_HE, int_dis_HE, color= 'navy', label = 'HE image int dis')
        
#         # Plotting time?
#         plt.figure(plot_counter_HE)  
#         plt.plot(energy_range_HE, energy_spectrum, label=f'HE {plot_counter_HE}')
#         plot_counter_HE += 1

#     # Iterate over each selected file for LE
#     for filepath in files_LE:
#         # Add this line for debugging the file paths
#         print("Processing file (LE):", filepath)

#         # Read the image
#         espec_img = imageio.imread(filepath)
#         energy_spectrum, energy_range_LE, int_dis_LE, screen_pos_mm_LE = acf.process_image(espec_img, maxWid_low, maxLen_low, projmat=projmat_low,
#                                                              pixel2mm=pixel2mm_low,
#                                                              screen_to_axis_distance=screen_to_axis_distance_mm_low,
#                                                              dE_ds_interpolator=dE_ds_interpolator_low,
#                                                              average_distance_covered=average_distance_covered_low,
#                                                              energy_interpolator=energy_interpolator_low,
#                                                              energy_partition=energy_partition_low,
#                                                              ROI_selection_percent=0.65,
#                                                              fine_cut_flag=True,
#                                                              bg_flag=True,
#                                                              PT_flag=True,
#                                                              norm_flag=False,
#                                                              plot_flag=False,
#                                                              cam_flag='L')

#         # Accumulate the energy spectrum
#         LE_energy_spectrum.append(energy_spectrum/1.995) # This is because the OD was 0.3 lower in the LE camera
        
#         # Plot the intensity distributions from the post_PT_image and see what the matching parameter is
#         plt.figure(plot_counter_LE)
#         plt.plot(screen_pos_mm_LE, int_dis_LE, color= 'darkgreen', label = 'LE image int dis')  
#         plt.legend()

#         # Plotting time?
#         plt.figure(plot_counter_LE) 

#         plt.plot(energy_range_LE, np.abs(energy_spectrum), label=f'LE {plot_counter_LE}') 
#         #!!! Used absolute here to visualise better and reduce issue with the very LE part of ds_dE

#         plt.xlabel('Energy (MeV)')
#         plt.ylabel('Counts')
#         plt.title('Overlayed Energy Spectras')
#         plt.legend()
#         plt.grid(True)
#         #plt.show()
#         plt.close()

#         plot_counter_LE += 1

#     # Calculate the average of the spectra analyzed
#     averaged_energy_spectra_HE = np.mean(HE_energy_spectrum, axis=0)
#     # averaged_energy_spectra_LE = np.mean(LE_energy_spectrum, axis=0)

#     # Calculate the std dev of the spectras analysed
#     std_dev_energy_spectrum_HE = np.std(HE_energy_spectrum, axis=0)
#     # std_dev_energy_spectrum_LE = np.std(LE_energy_spectrum, axis=0)

#     # Plotting the average spectra
#     plt.figure()
    
#     plt.plot(energy_range_HE, averaged_energy_spectra_HE, color='navy', linestyle= '-', label='Averaged HE Spectrum')
#     plt.fill_between(energy_range_HE, averaged_energy_spectra_HE - std_dev_energy_spectrum_HE, averaged_energy_spectra_HE + std_dev_energy_spectrum_HE, color='royalblue', alpha=0.75, label = 'HE-Error')
    
    # # Get the output file name from the user
    # output_file_name = input("Enter the name of the output file (without extension): ") + '.txt'

    # # Combine the x and y data into a single 2D array
    # data_to_save = np.column_stack((energy_range_HE, averaged_energy_spectra_HE))

    # # Save the data to a .txt file
    # np.savetxt(output_file_name, data_to_save, header='Energy Range HE\tAveraged Energy Spectra HE', fmt='%.6e', delimiter='\t')

    # print(f"Data saved to {output_file_name}")
    # # plt.plot(energy_range_LE, np.abs(averaged_energy_spectra_LE), color= 'darkgreen', linestyle= '-', label='Averaged LE Spectrum')
    # # plt.fill_between(energy_range_LE, averaged_energy_spectra_LE - std_dev_energy_spectrum_LE, averaged_energy_spectra_LE + std_dev_energy_spectrum_LE, color='green', alpha=0.25, label = 'LE-Error')

    # plt.xlabel('Energy (MeV)')
    # plt.ylabel('Counts')
    # plt.title('Energy Spectrum')
    # plt.legend()
    # plt.grid(True)
    # plt.show()
