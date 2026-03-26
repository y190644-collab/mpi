import numpy as np
import matplotlib.pyplot as plt
data_orig=[162.6,332.5,652.4,1796.3,3593.5,7171.8,14369.9,27900.1,55290.9,105407.5,209018.9]
data = [[ 1,1,1,1,1,1,1,1,1,1,1],
        [1.517386224,1.733275188,1.939100245,1.354848856,1.347409489,1.335771633,1.330239598,1.379401651,1.425209194,1.618211826,1.87844827],
        [4.262116648,4.16755286,4.267690958,3.064583586,2.702227884,2.469442855,1.32904449,1.379206136,1.411389651,1.614791566,1.874309378],
        [1.55969449,1.351686135,1.283759877,1.185228328,1.775613947,1.711920451,1.709592509,1.771150325,1.957296086,2.140144132,2.296126918],
        [2.767807632,2.720891368,2.803822598,2.10139085,2.700953386,1.337071229,1.328161151,1.379709455,1.416900608,1.627720028,1.88901714],
        [1.280801784,1.061823609,1.128906186,1.151589328,1.656890751,1.646281737,1.843851643,1.902359354,0.92175646,0.961659958,0.969289333]]
rows= ['Redesigned','Intel MPI','MVAPICH2','MPICH','Open MPI','XPMEM']
column_tag= ["8KB","16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB"]
markers=['o', 'v', '*', '<',   's', 'p', 'h', 'H', 'D', 'd', 'P', 'X']
# tabledata = [column_tag,data_orig]
tabledata = [data_orig,column_tag]
#设置行列标签
ax1=plt.axes()
ax1.set_ylabel('Speedup',fontsize=10)
ax1.set_yscale('log',base=2)
plt.grid(color='gray', linestyle='-', linewidth=0.5)
for i in range(0,len(data)):
    plt.plot(data[i],marker=markers[i],markersize=10,label=rows[i])
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=10,label=rows[i])
plt.subplots_adjust(bottom=0.3)
plt.xticks(rotation=90)
ax1.get_xaxis().set_visible(False)
font = {'family': 'Times New Roman', 'weight': 'normal', 'size': 14}
# plt.legend(prop=font)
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
plt.savefig('exp3_NODEA_AGT.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
