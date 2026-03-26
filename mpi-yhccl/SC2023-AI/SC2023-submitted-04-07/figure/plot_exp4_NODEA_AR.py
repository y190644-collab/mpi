import numpy as np
import matplotlib.pyplot as plt
data_orig=[914.2 ,970.6 ,1000.4 ,1045.0 ,1095.1 ,1214.6 ,1564.9 ,2806.5 ,6295.0 ,12021.7 ,24074.4 ,45064.7 ,75614.7 ,147857.5 ,298469.9]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [0.781436241,0.786746916,0.849937184,0.927786536,1.062755302,1.437380474,1.777972462,1.550068025,2.063050485,1.949775888,1.923242644,2.016398398,2.32125197,2.332826867,2.319985553],
        [0.277256385,0.17302341,1.033935424,1.03716907,1.111824834,1.364898164,1.728039323,2.379224455,2.400188779,2.299380704,1.434761126,1.308359654,1.398384583,1.374121677,1.430648028],
        [1.258556238,1.425357703,1.306303405,2.060486203,3.145688992,4.687980167,7.081709752,7.713843185,5.128120929,4.573790703,4.331208843,4.45855629,5.120235619,5.045662892,4.81644716],
        [0.111769024,0.873248172,0.899607652,0.959341249,1.214744335,1.564891541,2.258733266,3.401951153,4.17651907,4.62735918,5.978899308,6.494638666,8.261918194,8.98467068,8.817445976]]
rows= ['Redesigned','Intel MPI','MVAPICH2','MPICH','OMPI-hcoll']
column_tag= ["16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB","16MB","32MB","64MB","128MB","256MB"]
markers=['o', 'v', '*', '<',   's', 'p', 'h', 'H', 'D', 'd', 'P', 'X']
# tabledata = [column_tag,data_orig]
tabledata = [data_orig,column_tag]
#设置行列标签
ax1=plt.axes()
ax1.set_ylabel('Speedup',fontsize=10)
# ax1.set_yscale('log',base=2)
plt.grid(color='gray', linestyle='-', linewidth=0.5)
for i in range(0,len(data)):
    plt.plot(data[i],marker=markers[i],markersize=10,label=rows[i])
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=10,label=rows[i])
plt.subplots_adjust(bottom=0.3)
plt.xticks(rotation=90)
ax1.get_xaxis().set_visible(False)
font = {'family': 'Times New Roman', 'weight': 'normal', 'size': 14}
plt.legend(prop=font)
# the_table = plt.table(cellText=list(map(list, zip(*tabledata))),
#                     #   rowLabels=column_tag,
#                     colWidths=[0.18]*(len(data_orig)+1),
#                     # rowLabels=['Socekt-aware design'] ,
#                     # rowColours=colors,
#                     colLabels=['Msg Sz','Time (us)'],
#                     # colWidths=[0.1]*len(data_orig),
#                      loc='right')
the_table = plt.table(cellText=tabledata,
                    #   rowLabels=column_tag,
                    # colWidths=[0.18]*(len(data_orig)+1),
                    rowLabels=['Time (us)','Msg Sz'] ,
                    # rowColours=colors,
                    # colLabels=['Msg Sz','Time (us)'],
                    # colWidths=[0.1]*len(data_orig),
                     loc='bottom')
for cell in the_table._cells:
        the_table._cells[cell].get_text().set_rotation(90)
        the_table._cells[cell].get_text().set_size('medium')
the_table.scale(1,4)
# plt.show()
plt.savefig('exp4_NODEA_AR.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
