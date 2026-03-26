import numpy as np
import matplotlib.pyplot as plt
data_orig=[124.8,159.5,202.2,211.9,195.8,276.5,480.5,1246.5,2810.7,6679.2,13612.6,25231.7,50465.4,100354.9,202345.9]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [0.3128951,0.5911372,0.799968341,1.384191637,2.846269939,3.933271154,4.139818202,1.975088196,2.037153342,1.597514072,1.506912986,1.647074572,1.641364727,1.611962336,1.631770582],
        [0.21184079,0.301635935,0.446245714,0.787738405,1.813443219,2.707600024,3.151972793,4.05060557,3.637728339,2.754982846,2.612720865,1.779942829,1.818791234,1.891420891,1.926885347],
        [0.622838914,0.879427392,1.280071201,2.350685678,4.454842996,8.620866354,11.28470773,10.25852964,8.391419834,6.783429723,6.806997448,7.400767347,7.48993872,7.53763727,7.440548925],
        [1.293877338,2.017762382,3.124357322,5.959897719,5.339998501,6.364279506,7.076709035,5.586787827,4.972000718,3.812521356,3.705182086,4.116413942,4.122426569,4.207537185,4.152998427],
        [0.343623175,0.313635981,0.486542118,0.92202881,1.474264819,1.17672949,0.993314051,1.726196027,2.175037297,1.955181208,1.981503608,2.052094303,1.986963989,1.228291755,1.19328688]]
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
plt.savefig('exp3_NODEA_AR.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
