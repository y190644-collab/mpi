import numpy as np
import matplotlib.pyplot as plt
data_orig=[4.7,6.4,10.0,18.0,34.4,65.6,133.5,268.8,546.0,1346.0,2188.9,4082.2,7943.7,15977.5,33414.5,67594.6,125324.1]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [0.943461427,0.890087314,0.829613499,0.754943675,0.732459217,0.703129658,0.712989873,0.668683155,0.822398943,0.615403551,1.006109545,1.170731688,1.251310953,1.296643885,1.219836852,1.248452011,1.352195677],
        [0.88611354,0.897186328,0.978534229,0.944484163,0.964626689,3.598132049,3.359646203,2.857260233,1.71658541,1.270540332,1.357250099,1.219456862,1.265164405,1.271662066,1.207216088,1.226287941,1.288407602]]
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
plt.savefig('exp2_NODEB_Bcast.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
