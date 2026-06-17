#<>Declarations-----------------------------------------------------------
funcs=[]
match=0
#</>Declarations----------------------------------------------------------

#<>Functions--------------------------------------------------------------
def getperc(fname="",ufname=""):
    global match
    for i in fname:
        for x in ufname:
            if i == x:
                match+=1
    perc = (match/len(fname))*100
    match=0
    return perc

def evaluate(ufname_):
    global perclist
    perclist = []
    for i in funcs:
        perclist.append(getperc(i,ufname_))
    maxval = max(perclist)
    maxfunc = funcs[perclist.index(maxval)]
    return maxfunc
#</>Functions-----------------------------------------------------------------
#--------------------------------------End------------------------------------#