import numpy as np
import matplotlib.pyplot as plt
data_orig=[213.2,405.6,796.2,1717.1,3470.2,6818.5,13024.5,24830.5,49416.1,96287.6,190869.8]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,],
        [0.584575119,0.667641467,0.793440078,0.976677524,1.089036886,1.142509788,1.187522261,1.230854467,1.207807359,1.205013563,1.207775378],
        [0.494401996,0.656173176,0.828814324,0.938905678,1.547997214,1.588838984,1.477670232,1.187651829,1.187391163,1.180093594,1.192212878]]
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
plt.savefig('exp2_NODEB_AGT.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
