"""TB-001: REBOUND three-body reproducibility harness.

Records conservation error and outcome-oriented state. Research runs should
compare IAS15 against an independent method/precision configuration.
"""
import rebound, math

def invariants(sim):
    ps=sim.particles
    L=[0.,0.,0.]
    for p in ps:
        L[0]+=p.m*(p.y*p.vz-p.z*p.vy); L[1]+=p.m*(p.z*p.vx-p.x*p.vz); L[2]+=p.m*(p.x*p.vy-p.y*p.vx)
    return sim.energy(), math.sqrt(sum(x*x for x in L))

def run(initializer,t_end=100.,samples=1000,integrator="ias15"):
    s=rebound.Simulation(); s.G=1.; initializer(s); s.move_to_com(); s.integrator=integrator
    E0,L0=invariants(s); worstE=worstL=0.
    for i in range(1,samples+1):
        s.integrate(t_end*i/samples)
        E,L=invariants(s)
        worstE=max(worstE,abs((E-E0)/E0) if E0 else abs(E-E0))
        worstL=max(worstL,abs((L-L0)/L0) if L0 else abs(L-L0))
    return {"E0":E0,"L0":L0,"max_rel_E_error":worstE,"max_rel_L_error":worstL}
