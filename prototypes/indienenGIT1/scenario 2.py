A=createwerknemer(credits,index)
pushstack(index)
B=createwerknemer(credits,index)
pushstack(index)
bestelling=createbestelling(credits,timestamp)
enqueue(bestelling)
bestelling2=createbestelling(credits,timestamp)
enqueue(bestelling2)
setttime(2)
voorste=getfront()
1ste-werknemer=gettop()
1ste-werknemer.addworkload(getcredits(voorste))
stack.pop #nu is de 1ste wekrnemer weg en is de 2de de voorste
dequeue()
2de-bestelling=getfront()
2de-werknemer=gettop()
2de-werknemer.addworkload(getcredits(voorste))
increasetime()
werknemer.workloaddec()
klaar=werknemer.workdone()
if klaar==True:
    werknemer.pushstack()
    werknemer.workload=0
    bst.insert(bestelling)


