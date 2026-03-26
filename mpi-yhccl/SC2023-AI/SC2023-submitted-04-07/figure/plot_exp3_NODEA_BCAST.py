import numpy as np
import matplotlib.pyplot as plt


data_orig=[10.3,13.2,26.8,50.6,83.6,158.2,337.6,663.1,1662.2,3292.0,6539.0,13497.3,26373.5,52506.0,107997.6]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.736886945,2.194464242,3.071319722,3.514738214,2.539209444,2.887215588,2.71794703,3.37563003,3.642348158,3.245059168,2.949395048,2.564383197,2.519203134,2.619304563,2.611413938],
        [1.311545897,1.560706216,1.221105204,1.240849603,1.527085409,1.571425744,1.455240396,1.498676031,1.303579985,2.09396999,2.12798308,2.08393745,2.139740921,2.210621259,2.155993494],
        [2.50397564,3.667970709,3.680386259,3.593228275,4.121070589,2.690652644,2.190033951,2.09751183,1.993728026,2.534916343,2.512260798,2.476656837,2.550534806,2.841808858,2.858283249],
        [2.393457657,4.665920519,4.925945455,5.435799561,6.806392549,7.326832467,6.543261371,7.116168345,5.759009549,5.427388134,5.310470542,5.058721472,5.104664905,5.256833828,5.117689767],
        [2.125351404,2.373557657,2.417035902,3.31262951,1.701240683,1.119789249,0.793305676,0.875319971,1.40610376,1.985613881,1.80468071,1.926410378,2.041441022,0.935012685,0.848797367]]
rows= ['Redesigned','Intel MPI','MVAPICH2','MPICH','Open MPI','XPMEM']
column_tag= ["16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB","16MB","32MB","64MB","128MB","256MB"]
markers=['o', 'v', '*', '<',   's', 'p', 'h', 'H', 'D', 'd', 'P', 'X']
# tabledata = [column_tag,data_orig]
tabledata = [data_orig,column_tag]
#设置行列标签
ax1=plt.axes()
ax1.set_ylabel('Speedup',fontsize=10)
ax1.set_yscale('log',base=2)
plt.grid(color='gray', linestyle='-', linewidth=0.5)
for i in range(0,len(data)):
    plt.plot(data[i],marker=markers[i],markersize=8,label=rows[i])
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=10,label=rows[i])
plt.subplots_adjust(bottom=0.3)
plt.xticks(rotation=90)
ax1.get_xaxis().set_visible(False)
font = {'family': 'Times New Roman', 'weight': 'normal', 'size': 14}
plt.legend(prop=font,loc='upper left')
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
plt.savefig('exp3_NODEA_Bcast.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
