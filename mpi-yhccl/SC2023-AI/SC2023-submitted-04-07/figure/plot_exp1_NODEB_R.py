import numpy as np
import matplotlib.pyplot as plt
data_orig=[119.8,112.9,124.2,149.0,172.5,212.6,285.1,555.7,1173.3,2599.9,5183.4,10912.6,20925.7,42124.3,84295.2]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.582231944,1.685739939,1.564110512,1.468832975,1.4144619,1.27283132,1.114514637,1.09793157,0.984324702,1.169023969,1.043124715,1.003661057,1.047334054,1.033012864,1.072446742],
        [0.414921373,0.691769814,0.991684003,1.516394732,2.410783898,2.979387013,3.615150028,4.183747182,3.819435909,3.444936163,3.393773087,3.201267519,3.308939105,3.267284222,3.279501077],
        [0.124840187,0.2046358,0.303435779,0.463441685,0.771591216,0.97312497,1.323974219,2.277853553,2.528908766,2.328662896,2.249031054,2.171608272,2.281863967,2.267645088,2.269152028]]
rows= ['Socket-aware MA','MA', 'DPML', 'RG']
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
    plt.plot(data[i],marker=markers[i],markersize=6,label=rows[i])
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
plt.savefig('exp1_NODEB_R.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
