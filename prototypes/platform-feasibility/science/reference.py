"""Independent SciPy DOP853 reference for the seeded fixed-central-mass SI fixture."""
import argparse
import json
import math
import subprocess
import time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

MU = 1.32712440018e20
R = 149_597_870_700.0
PERIOD = 2 * math.pi * math.sqrt(R**3 / MU)

def reference(seed=42):
    phase = ((seed * 1664525 + 1013904223) & 0xFFFFFFFF) / 2**32 * 2 * math.pi
    speed = math.sqrt(MU / R)
    initial = np.array([R*math.cos(phase), R*math.sin(phase), -speed*math.sin(phase), speed*math.cos(phase)])
    def derivative(_t, y):
        return np.concatenate((y[2:], -MU*y[:2]/np.linalg.norm(y[:2])**3))
    start = time.perf_counter()
    solution = solve_ivp(derivative, (0, PERIOD), initial, method="DOP853", rtol=1e-12,
                         atol=[1e-2, 1e-2, 1e-8, 1e-8], t_eval=np.linspace(0, PERIOD, 4097))
    elapsed = (time.perf_counter()-start)*1000
    if not solution.success or not np.isfinite(solution.y).all():
        raise RuntimeError("reference integration failed")
    radii = np.linalg.norm(solution.y[:2], axis=0)
    energy = np.sum(solution.y[2:]**2, axis=0)/2-MU/radii
    h = solution.y[0]*solution.y[3]-solution.y[1]*solution.y[2]
    angle = np.unwrap(np.arctan2(solution.y[1], solution.y[0]))
    return {"position_m": solution.y[:2,-1].tolist(), "velocity_m_s": solution.y[2:,-1].tolist(),
        "position_error_relative": float(np.linalg.norm(solution.y[:2,-1]-initial[:2])/R),
        "period_error_relative": float(abs(2*math.pi/(angle[-1]-angle[0])-1)),
        "max_energy_drift_relative": float(np.max(np.abs((energy-energy[0])/energy[0]))),
        "max_angular_momentum_drift_relative": float(np.max(np.abs((h-h[0])/h[0]))), "runtime_ms": elapsed}

def compare(worker):
    results = []; ref = reference()
    for steps in (4096,8192):
        samples=[]; states=[]; roundtrips=[]
        for _ in range(5):
            start=time.perf_counter()
            p=subprocess.run([str(worker)],input=json.dumps({"steps":steps,"seed":42}),capture_output=True,text=True,timeout=5,check=True)
            roundtrips.append((time.perf_counter()-start)*1000)
            data=json.loads(p.stdout); states.append(data["state"]); samples.append(data["runtime_ms"])
        s=states[0]; limit=6e-6 if steps==4096 else 1.5e-6
        delta=float(np.linalg.norm(np.array(s["position_m"])-ref["position_m"])/R)
        checks={"position":s["position_error_relative"]<limit,"reference_position":delta<limit,
            "period":s["period_error_relative"]<1e-6,"energy":s["max_energy_drift_relative"]<1e-10,
            "angular_momentum":s["max_angular_momentum_drift_relative"]<1e-11,
            "finite":all(math.isfinite(x) for x in s["position_m"]+s["velocity_m_s"]),"repeat":all(x==s for x in states)}
        results.append({"state":s,"reference_position_difference_relative":delta,"runtime_ms_samples":samples,
                        "process_roundtrip_ms_samples":roundtrips,"checks":checks})
    checks={"convergence":results[0]["state"]["position_error_relative"]>3.5*results[1]["state"]["position_error_relative"],
        "reference_position":ref["position_error_relative"]<1e-9,"reference_energy":ref["max_energy_drift_relative"]<1e-9,
        "reference_angular_momentum":ref["max_angular_momentum_drift_relative"]<1e-9}
    for name,payload in [("invalid_input",'{"steps":0,"seed":42}'),("malformed_input",'{broken')]:
        p=subprocess.run([str(worker)],input=payload,capture_output=True,text=True,timeout=5)
        checks[name+"_exit_2"]=p.returncode==2
    passed=all(checks.values()) and all(all(r["checks"].values()) for r in results)
    return {"status":"PASS" if passed else "FAIL","seed":42,"mu_m3_s2":MU,"radius_m":R,"duration_s":PERIOD,
            "reference":ref,"rust":results,"checks":checks,"limitations":"One fixed-central-mass orbit; no 5 Gyr inference."}

if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("--worker",type=Path,required=True); p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(); report=compare(a.worker.resolve()); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8"); print(report["status"])
    raise SystemExit(0 if report["status"]=="PASS" else 1)
