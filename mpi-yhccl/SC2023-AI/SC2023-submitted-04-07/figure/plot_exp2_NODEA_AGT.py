import numpy as np
import matplotlib.pyplot as plt
data_orig=[244.8,456.5,891.5,1744.0,3488.8,6962.9,13951.3,27087.4,53680.4,102337.4,202931.0]
data = [[ 1,1,1,1,1,1,1,1,1,1,1],
        [0.644953735,0.707037984,0.71048741,1.046082075,1.521447141,1.59961651,1.56052047,1.612977116,1.620523432,1.69974022,1.715040053],
        [0.733688747,0.771135746,0.73712714,1.049889421,1.53520656,1.550966575,1.55583224,1.615206119,1.625957106,1.708787849,1.716018681]]
rows= ['LMsgImp','SMsgImp','Memmove']
column_tag= ["8KB","16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB"]
markers=['o', 'v', '*', '<',   's', 'p', 'h', 'H', 'D', 'd', 'P', 'X']
tabledata = [column_tag,data_orig]
tabledata = [data_orig,column_tag]
#设置行列标签
ax1=plt.axes()
ax1.set_ylabel('Speedup',fontsize=10)
# ax1.set_yscale('log',base=2)
plt.grid(color='gray', linestyle='-', linewidth=0.5)
for i in range(0,len(data)):
    plt.plot(data[i],marker=markers[i],markersize=10,label=rows[i])
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=10,label=rows[i])
# plt.subplots_adjust(bottom=0.3)
# plt.subplots_adjust(right=0.7,bottom=0.3)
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
plt.savefig('exp2_NODEA_AGT.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
