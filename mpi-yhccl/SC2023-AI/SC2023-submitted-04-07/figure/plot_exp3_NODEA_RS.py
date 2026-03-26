import numpy as np
import matplotlib.pyplot as plt
data_orig=[114.1,153.2,198.3,208.0,337.7,561.0,244.3,366.5,839.8,2927.2,5885.9,11749.0,23523.9,46636.8,94513.4]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [0.363464527,0.444437675,0.688973553,1.439511221,1.659231353,1.724445929,6.927258286,6.708278423,5.843642341,3.263029387,2.952353944,2.989791086,2.616677536,2.608159015,2.564265008],
        [0.191472219,0.270875658,0.471003647,0.946992844,1.074903268,1.606344001,1.430565754,2.7814931,3.474074882,2.278162508,2.446772148,2.503391231,2.567700048,2.578252547,2.543100465],
        [0.241629155,0.333310253,0.529118948,2.075933671,1.948357834,1.457652841,6.524476916,8.453489311,3.925672577,3.238276868,4.173764038,4.149212032,4.360590213,4.366393206,4.38265833],
        [0.369623024,0.485727336,0.695065349,1.224325792,2.14321297,3.333988734,16.12018618,23.03371465,26.35354857,17.58570129,7.38105629,7.360043562,7.064732092,7.003517676,6.599792914],
        [0.089214092,0.084996465,0.088603412,0.123118123,0.126194327,0.145790845,0.668108145,1.182283535,2.163046303,1.733789093,1.774461321,1.758172927,1.747273898,1.395469968,1.397297425]]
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
plt.savefig('exp3_NODEA_RS.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
