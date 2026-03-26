import numpy as np
import matplotlib.pyplot as plt
data_orig=[121.9,141.5,183.0,208.5,132.2,155.4,313.4,563.6,990.8,2965.4,6132.4,12113.2,24389.7,49140.7,99833.0]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.059057605,1.164711453,1.067569783,1.075581814,1.258376825,1.316972586,1.268881741,1.406363396,1.39384584,1.204384295,1.172610477,1.168775257,1.220645644,1.200543599,1.179318392],
        [0.443739959,0.808035978,1.253228841,1.858304835,5.1889403,8.274023373,7.431665058,3.770960001,4.563914901,2.915758355,2.748683321,2.770921411,2.750663583,2.735181131,2.691657077],
        [0.312771449,0.492438312,0.734530383,1.279576495,3.425817563,6.015458674,4.226700576,4.877673279,5.75941527,4.221187133,4.014368439,4.043117676,4.058755508,3.974207104,3.90595453]]
rows= ['Socket-aware MA','MA', 'DPML', 'RG']
column_tag= ["16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB","16MB","32MB","64MB","128MB","256MB"]
markers=['o', 'v', '*', '<',   's', 'p', 'h', 'H', 'D', 'd', 'P', 'X']
tabledata = [column_tag,data_orig]
tabledata = [data_orig,column_tag]

#设置行列标签
ax1=plt.axes()
ax1.set_ylabel('Speedup',fontsize=10)
ax1.set_yscale('log',base=2)
plt.grid(color='gray', linestyle='-', linewidth=0.5)
for i in range(0,len(data)):
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=6,label=rows[i])
    plt.plot(data[i],marker=markers[i],markersize=10,label=rows[i])
# plt.subplots_adjust(right=0.7,bottom=0.3)
plt.subplots_adjust(bottom=0.3)
plt.xticks(rotation=90)
ax1.get_xaxis().set_visible(False)
font = {'family': 'Times New Roman', 'weight': 'normal', 'size': 8}
plt.legend(prop=font)
# the_table = plt.table(cellText=list(map(list, zip(*tabledata))),
#                     #   rowLabels=column_tag,
#                     colWidths=[0.2]*(len(data_orig)+1),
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
plt.savefig('exp1_NODEA_R.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
