# CampusRun model - all assumptions explicit
students=4.33e7            # AISHE 2021-22
spend_m=1000               # out-of-mess food spend / student / month (assumption)
TAM=students*spend_m*12/1e7
campuses=4800              # Campus Streaks footprint
res_per=2500               # resident/near-campus students per campus (assumption)
online_m=700               # online food spend / month (assumption)
sam_students=campuses*res_per
SAM=sam_students*online_m*12/1e7
# SOM yr3
live=1000; adopt=0.25; runs_m=4; aov=260
som_users=live*res_per*adopt
SOM=som_users*runs_m*aov*12/1e7
print(f"TAM {TAM:,.0f} Cr | SAM students {sam_students/1e7:.2f} Cr SAM {SAM:,.0f} Cr | SOM users {som_users/1e5:.2f} L SOM GOV {SOM:,.0f} Cr")
# unit econ per order
od = dict(de_cost=48, fee=30, commission=0.20*aov, pf=12)
run = dict(trip=130, orders_per_trip=6, fee=9, pf=12)
run_cost=run['trip']/run['orders_per_trip']
print("run cost/order",round(run_cost,1),"saving",48-run_cost)
cm_od = od['commission']+od['fee']+od['pf']-od['de_cost']
cm_run= 0.20*aov + run['fee']+run['pf']-run_cost
print("CM/order on-demand",cm_od,"run",round(cm_run,1))
# 3-yr ramp
for y,(c,a) in enumerate([(30,0.15),(300,0.20),(1000,0.25)],1):
    u=c*res_per*a; orders=u*runs_m*12; gov=orders*aov/1e7
    incr=0.4
    cm=orders*cm_run/1e7
    print(f"Y{y}: campuses {c} users {u/1e5:.2f}L orders {orders/1e6:.1f}M GOV {gov:.0f}Cr CM {cm:.0f}Cr incrementalGOV {gov*incr:.0f}Cr")
# pilot: 3 campuses, 8 weeks
