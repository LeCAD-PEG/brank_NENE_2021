import numpy as np
import os

###############################################################################
#                           Calculate plasma profile                          #
###############################################################################


file_smiter = os.path.expanduser('~/smiter-compute/west_benchmark/power/powcal_powx.vtk')
file_compare = './compare.vtk'
data_res_smiter = np.loadtxt('./smiter.csv', delimiter=',', skiprows=1)
data_res_pfcflux = np.loadtxt('./pfcflux.csv', delimiter=',', skiprows=1)


with open(file_smiter, 'r') as f, open(file_compare, 'w') as f_out:
    for i in range(5):
        line = f.readline()
        f_out.write(line)
    line = f.readline()
    f_out.write(line)
    npts = int(line.split()[1])

    for i in range(npts):
        pt = f.readline()
        f_out.write(pt)

    line = f.readline()
    f_out.write(line)
    line = f.readline()
    f_out.write(line)
    ncells = int(line.split()[1])
    
    for i in range(ncells):
        ids = f.readline()
        f_out.write(ids)

    line = f.readline()
    f_out.write(line)
    line = f.readline()
    f_out.write(line)
    line = f.readline()
    f_out.write(line)

    for i in range(ncells):
        line = f.readline()
        f_out.write(line)

    line = f.readline()
    f_out.write(line)
    line = f.readline()
    f_out.write(line)
    f_out.write("POINT_DATA "+str(npts))
    f_out.write("SCALARS Q_compare float 1\n")
    f_out.write("LOOKUP_TABLE default\n")

    for i in range(len(data_res_smiter[:, 5])):
        if data_res_smiter[i, 5] == 0:
            f_out.write('0 \n')
        else:
            diff = np.abs(100-100*np.abs(data_res_pfcflux[i, 6]/(data_res_smiter[i, 5]/1e6)))
            f_out.write(str(diff)+'\n')

    f_out.write("SCALARS psi_compare float 1\n")
    f_out.write("LOOKUP_TABLE default\n")
    for i in range(len(data_res_smiter[:, 5])):
        if data_res_smiter[i, -3] == 0:
            f_out.write('0 \n')
        else:
            diff = np.abs(100 - 100*np.abs(data_res_pfcflux[i, 15]/data_res_smiter[i, -3]))
            f_out.write(str(diff)+'\n')

    f_out.write("SCALARS angle_compare float 1\n")
    f_out.write("LOOKUP_TABLE default\n")
    for i in range(len(data_res_smiter[:, 5])):
        if data_res_smiter[i, -3] == 0:
            f_out.write('0 \n')
        else:
            diff = np.abs(100 - 100*np.abs(data_res_pfcflux[i, 0]/data_res_smiter[i, 6]))
            f_out.write(str(diff)+'\n')

    f_out.write("SCALARS drsep_compare float 1\n")
    f_out.write("LOOKUP_TABLE default\n")
    for i in range(len(data_res_smiter[:, 5])):
        if data_res_smiter[i, -3] == 0:
            f_out.write('0 \n')
        else:
            diff = np.abs(100 - 100*np.abs(data_res_pfcflux[i, 19]/data_res_smiter[i, 11]))
            f_out.write(str(diff)+'\n')

    f_out.write("SCALARS Bz_compare float 1\n")
    f_out.write("LOOKUP_TABLE default\n")
    for i in range(len(data_res_smiter[:, 5])):
        if data_res_smiter[i, -3] == 0:
            f_out.write('0 \n')
        else:
            diff = np.abs(100 - 100*np.abs(data_res_pfcflux[i, 4]/data_res_smiter[i, 9]))
            f_out.write(str(diff)+'\n')

    f_out.write("SCALARS Bphi_compare float 1\n")
    f_out.write("LOOKUP_TABLE default\n")
    for i in range(len(data_res_smiter[:, 5])):
        if data_res_smiter[i, -3] == 0:
            f_out.write('0 \n')
        else:
            diff = np.abs(100 - 100*np.abs(data_res_pfcflux[i, 2]/data_res_smiter[i, 8]))
            f_out.write(str(diff)+'\n')
