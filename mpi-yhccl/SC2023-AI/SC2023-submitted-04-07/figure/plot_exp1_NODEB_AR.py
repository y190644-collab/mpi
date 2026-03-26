import numpy as np
import matplotlib.pyplot as plt
data_orig=[151.6,182.5,288.2,287.2,292.8,465.8,780.7,1789.2,3743.6,6599.0,13313.9,28847.5,62184.7,126418.7,255906.6]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.361687663,1.163599509,1.263398625,1.1862707,1.208001242,0.950915923,1.167682062,1.060776422,1.069121737,1.042516311,1.047062764,1.036272625,1.037884757,1.037472096,1.038634957],
        [0.62912033,0.558304669,0.561663698,1.632409825,2.529377095,2.109133519,2.016174673,1.88546179,1.694703559,1.597443352,1.589168916,1.507131644,1.546116769,1.491626436,1.489442028],
        [0.168640091,0.233949881,0.296451462,1.106019387,1.346599896,1.177356868,1.52675795,1.743851249,1.733025843,1.689224581,1.674514008,1.630209582,1.645231259,1.616152456,1.604047419],
        [0.534923258,0.536050861,0.505791963,0.664752879,0.866429705,0.76564134,0.912018967,1.185590514,1.15671175,1.171703655,1.214285351,1.265003433,1.788334301,1.861987801,1.914368441],
        [0.169654901,0.273287312,0.291143371,0.525843087,0.983918399,1.222160479,1.408591351,1.737935395,1.688966087,1.606776532,1.699087891,1.714826277,1.634138475,1.648744846,1.567411764]]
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
    # plt.plot(column_tag,data[i],marker=markers[i],markersize=6,label=rows[i])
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
plt.savefig('exp1_NODEB_AR.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
