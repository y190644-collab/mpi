import numpy as np
import matplotlib.pyplot as plt
data_orig=[141.2,153.8,173.2,192.5,210.3,271.4,531.8,1289.5,4050.2,8194.2,16259.6,32759.3,66392.1,131682.6,260297.7]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.119499266,1.268233467,1.231836846,1.238762575,1.1195127,1.246466274,1.098206902,1.029182765,0.994203169,1.018981697,1.055640054,1.041786663,1.022925929,1.029192834,1.042489775],
        [0.504614076,0.868996137,1.314245971,2.262786778,3.892407231,5.855664452,5.825125318,2.851387822,1.646949846,1.463197116,1.371764833,1.352687674,1.328935376,1.351315933,1.34499683],
        [0.40265856,0.783753672,0.713043419,1.134447476,2.047641588,2.821249968,3.286259244,3.06399326,2.175957272,2.051915421,2.037229652,1.996639573,1.971811284,2.00311506,1.991280448],
        [0.789826487,0.777430973,0.849870385,1.110999703,1.58913827,2.216186075,2.199852797,1.667630211,1.054999509,1.200717069,1.378722331,1.389850746,1.38355594,1.452582426,1.477421187],
        [0.475022336,0.54626156,0.841265215,1.468225787,2.761494766,4.537204827,2.690523469,2.546164734,1.90542312,2.209057531,2.300078862,2.308207299,2.31978533,2.357093938,2.448863731]]
rows= ['Socekt-aware design', 'MAAR', 'DPML', 'RG', 'Ring', 'Rabenseifner']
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
    plt.plot(data[i],marker=markers[i],markersize=10,label=rows[i])
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=6,label=rows[i])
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
plt.savefig('exp1_NODEA_AR.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
