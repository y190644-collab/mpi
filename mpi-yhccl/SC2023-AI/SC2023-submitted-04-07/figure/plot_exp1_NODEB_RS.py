import numpy as np
import matplotlib.pyplot as plt
data_orig=[83.9,94.7,109.2,128.1,151.1,183.3,273.9,481.7,1098.7,2438.0,4956.5,10208.4,19770.6,40141.1,80077.9]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.779427824,1.655209204,1.541452033,1.462223261,1.364746992,1.238198734,0.927409663,1.041511734,0.926775289,1.112661091,1.045198224,1.020751703,1.061834288,1.041778732,1.046286186],
        [0.272010674,0.410277333,0.738244366,1.051661426,1.68937844,2.12526936,2.419424579,2.816218357,2.572688636,2.386315265,2.342338225,2.253795764,2.31494196,2.267456279,2.240315919],
        [0.285989226,0.377826242,0.417394343,0.517168012,0.553564735,0.736151927,1.002717657,1.147490134,1.039656213,1.083759389,1.840316685,1.485479756,2.60495837,2.526392241,2.694529733],
        [0.151098432,0.242437987,0.372679761,0.603397527,0.993616718,1.618005625,2.191918593,3.414763782,3.565377747,3.277888412,3.359677964,3.287579514,3.409326738,3.397759254,3.428265028]]
rows= ['Socekt-aware design', 'MARS', 'DPML', 'Ring', 'Rabenseifner']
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
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=8,label=rows[i])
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
plt.savefig('exp1_NODEB_RS.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
