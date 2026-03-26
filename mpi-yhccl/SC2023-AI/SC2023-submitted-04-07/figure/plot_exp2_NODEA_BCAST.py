import numpy as np
import matplotlib.pyplot as plt


data_orig=[5.9,7.9,14.6,22.2,44.9,93.8,162.8,299.2,620.5,1020.3,1648.4,3234.4,6447.9,12978.0,25904.7,51666.0,107362.6]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [0.88605498,0.898891456,0.726577631,0.805026138,0.715334558,0.635437567,0.70611441,0.751777189,0.720649707,0.832068636,1.269207911,1.74590805,1.694583609,1.679844395,1.666385142,1.752980007,1.670249634],
        [0.844750104,1.082915117,0.857582068,1.030796113,0.961957151,0.925664933,0.940057311,0.974216803,0.953799025,0.974004543,1.337534295,1.716741932,1.703436839,1.672477471,1.659978331,1.712677679,1.754077304]]
rows= ['LMsgImp','SMsgImp','Memmove']
column_tag= ["4KB","8KB","16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB","16MB","32MB","64MB","128MB","256MB"]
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
plt.savefig('exp2_NODEA_Bcast.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
