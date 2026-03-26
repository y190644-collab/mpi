import numpy as np
import matplotlib.pyplot as plt
data_orig=[121.9 ,141.5 ,183.0 ,208.5 ,132.2 ,155.4 ,313.4 ,563.6 ,990.8 ,2965.4 ,6132.4 ,12113.2 ,24389.7 ,49140.7 ,99833.0]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [0.384793364,0.357401309,0.473769918,1.31417213,2.175879283,3.087735552,2.733173154,2.2888299,2.492486189,1.848483602,1.777703056,2.063054036,2.097675253,2.08275189,1.986088607],
        [0.355428656,0.557483286,0.776650856,1.091953637,3.174669087,5.499244047,5.64559442,5.440813603,8.30788057,6.129439464,5.835573629,7.069364203,7.194283825,6.927901873,6.813708057],
        [0.265406421,0.404913005,0.629090253,1.539541263,4.682958929,9.812703866,12.04029062,15.52131157,14.87838929,9.680304291,9.400421925,9.617204608,9.60139728,9.584165363,9.539453059],
        [0.288871932,0.480904864,0.742491639,1.224606649,2.178231601,3.867936667,4.632859814,5.84418889,6.936812327,4.864591117,4.637154714,5.045478922,4.921725667,4.819140485,4.795641759],
        [0.074970332,0.061160924,0.073891785,0.111490646,0.296165025,0.502812234,0.496841231,0.610377861,1.66010934,1.670564599,1.733479413,1.781357602,1.70916793,1.675269908,1.41678841]]
rows= ['Redesigned','Intel MPI','MVAPICH2','MPICH','Open MPI','XPMEM']
column_tag= ["16KB","32KB","64KB","128KB","256KB","512KB","1MB","2MB","4MB","8MB","16MB","32MB","64MB","128MB","256MB"]
markers=['o', 'v', '*', '<',   's', 'p', 'h', 'H', 'D', 'd', 'P', 'X']
# tabledata = [column_tag,data_orig]
tabledata = [data_orig,column_tag]
#设置行列标签
ax1=plt.axes()
ax1.set_ylabel('Speedup',fontsize=10)
ax1.set_yscale('log',base=2)
ax1.set_ylim(bottom=0.5)
plt.grid(color='gray', linestyle='-', linewidth=0.5)
for i in range(0,len(data)):
    plt.plot(data[i],marker=markers[i],markersize=10,label=rows[i])
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=10,label=rows[i])
plt.subplots_adjust(bottom=0.3)
plt.xticks(rotation=90)
ax1.get_xaxis().set_visible(False)
font = {'family': 'Times New Roman', 'weight': 'normal', 'size': 14}
plt.legend(prop=font,loc='upper left')
# plt.legend()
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
plt.savefig('exp3_NODEA_R.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
