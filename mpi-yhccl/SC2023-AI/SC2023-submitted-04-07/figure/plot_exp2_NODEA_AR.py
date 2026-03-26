import numpy as np
import matplotlib.pyplot as plt
data_orig=[107.0,130.7,142.4,149.7,159.6,175.8,248.0,383.5,699.5,1330.6,2837.1,6728.9,13848.6,25601.0,51598.4,103035.1,206325.0]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.010116361,0.888122217,0.995203087,0.991560466,0.883917928,0.851083358,0.855178676,0.867118391,0.76810524,0.969662109,1.436636225,1.220245356,1.198941039,1.311547098,1.321466788,1.294218651,1.297516683],
        [0.99274924,0.914316574,0.902300325,0.99610265,0.883917928,1.020972682,0.986718666,0.771953477,0.758479078,0.977753795,1.461602986,1.225497175,1.207939866,1.304531101,1.291598823,1.29906964,1.305872551]]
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
plt.savefig('exp2_NODEA_AR.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
