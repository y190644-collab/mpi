import numpy as np
import matplotlib.pyplot as plt
data_orig=[114.1,153.2,198.3,208.0,337.7,561.0,244.3,366.5,839.8,2927.2,5885.9,11749.0,23523.9,46636.8,94513.4]
data = [[ 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1.102861307,1.14367777,1.255977168,1.354435955,1.441635466,1.712263312,5.191349326,2.473957526,1.507308546,1.130457252,1.132091076,1.152886241,1.179145086,1.231925709,1.235536937],
        [0.602563699,0.729051199,1.020245612,2.095480785,2.264563231,2.410394286,9.6523639,6.056264206,5.458449332,2.768679622,2.700788631,2.719958072,2.717473433,2.725650656,2.678762821],
        [0.963405447,0.798123673,0.746159299,1.052640548,0.992904354,1.068554566,4.855614909,5.941126736,5.128303342,3.362764306,3.867787401,3.884926022,3.917720167,4.139181799,4.289630898],
        [0.374181709,0.231294194,0.247180086,0.464165169,0.481455142,0.568671276,2.783261603,4.985234628,6.047790308,4.459220885,4.589462154,4.705192891,4.849081196,4.941239415,4.986705086]]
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
plt.savefig('exp1_NODEA_RS.pdf',
            # bbox_inches='tight',
            # dpi=150
            )
