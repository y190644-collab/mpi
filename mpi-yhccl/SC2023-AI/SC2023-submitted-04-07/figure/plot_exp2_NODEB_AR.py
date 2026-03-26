import numpy as np
import matplotlib.pyplot as plt
data_orig=[306.7,260.6,237.2,278.2,342.5,521.5,962.7,1804.7,3470.2,6935.6,13051.5,27724.8,49086.1,102740.0,195132.9]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [0.631030025,0.824426142,0.981249729,1.039346829,0.832828932,0.792304246,0.843252984,1.0209419,1.098771059,1.119917493,1.219214007,1.098274488,1.198609639,1.217600072,1.239029114],
        [0.488180791,0.740207486,1.209299414,1.028878035,0.85490976,0.91498004,0.833002247,1.026823382,1.078434126,1.106608762,1.187643748,1.122940181,1.280115459,1.221984517,1.292948347]]
rows= ['LMsgImp','SMsgImp','Memmove']
column_tag= ["16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB","16MB","32MB","64MB","128MB","256MB"]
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
plt.savefig('exp2_NODEB_AR.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
