import subprocess 
import os
import sys

# "yhinfo -M cab0_4 -p test653 --state=idle"
def fetch_idle_node_list(PartitionN,Rack_ID):
    env_dist = os.environ
    # status,output = subprocess.getstatusoutput("yhinfo -p "+PartitionN+" --state=idle")
    # status,output = subprocess.getstatusoutput("yhinfo " +  " -p " + PartitionN + " --state=idle" )
    status,output = subprocess.getstatusoutput("squeue -j 1927453 ")
    output="cn[12584-12610,12619-12664,12680-12714,12798-12817,12822-12835]"
    # rs = output.find('idle cn[')
    rs = output.find('cn[')
    output = output[rs:]
    start=output.find('[')
    end=output.find(']') 
    tmp = (output[start+1:end]).split(',')
    IdleNodeVec=[]
    for nodestr in tmp:
        t = nodestr.find('-')
        if t==-1:
            IdleNodeVec.append(int(nodestr))
        else:
            start=int(nodestr[:t])
            end  =int(nodestr[t+1:])
            for nodeid in range(start,end+1):
                IdleNodeVec.append(nodeid)
    return IdleNodeVec


def main(argv):
    IdleNodeVec=None
    if len(argv) > 1:
        ff = open("../GLEX_Coll_lib/"+argv[1])
        freeNodes = ff.readline()
        freeNodes = (freeNodes.replace("\n",""))
        IdleNodeVec = freeNodes.split(',')
        # print(IdleNodeVec)
    else:
        # status,output = subprocess.getstatusoutput("yhinfo -M cab0_4 -p test653 --state=idle")
        # start = output.find("cn[")
        # end = output.find("]")
        # freeNodes = output[start-1:end+1]
        # print(freeNodes)
        IdleNodeVec = fetch_idle_node_list("thmt1","cab0_4")
        for i in range(0,len(IdleNodeVec)):
            IdleNodeVec[i] = "cn"+str(IdleNodeVec[i])
        # print(IdleNodeVec)

    # for 
    # cmd_cat="clush -w "+ freeNodes + " -b \"free -g\""
    # print(cmd_cat)
    # status,output = subprocess.getstatusoutput(cmd_cat)
    # print(output)
    # cmd="clush -w " +freeNodes + " -b \"rm -rf /dev/shm/*\""
    # print(cmd)
    # status,output = subprocess.getstatusoutput(cmd)
    # print(output)
    for nodename in IdleNodeVec:
        cmd = "/usr/bin/nss_yhpc_ssh -o stricthostkeychecking=no "+nodename+" \"rm -rf /dev/shm/2-"+nodename+"\""
        print(cmd)
        status,output = subprocess.getstatusoutput(cmd)
        print(status,output)
if __name__ == '__main__':
    main(sys.argv)


#     clush -w cn[3072-3279,3312-3648,3652,3678-3805,3825,4086-4095] -b "free -g"
# clush -w cn[3072-3279,3312-3648,3652,3678-3805,3825,4086-4095] -b "rm -rf /dev/shm/*"