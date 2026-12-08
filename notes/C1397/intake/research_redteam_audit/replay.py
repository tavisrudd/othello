import concurrent.futures, subprocess, pathlib, json, time, sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data/audit_work/prev'); out=pathlib.Path(__file__).parent/'replays';out.mkdir(exist_ok=True)
plans={'selmer_research_packet':['verify.py','kummer_witness.py','verify_depth3.py'],'kummer_research_packet':['certify_walks.py','verify_norms.py','rank_bounds.py','verify_symbolic.py'],'tower_return_packet':['verify_returns.py','verify_geometry.py'],'optimal_selmer_fields_packet':['verify_optimal.py'],'period_one_packet':['verify_geometry.py','verify_local.py','verify_tensor.py','verify_raw.py'],'exceptional_descent_packet':['verify_descent.py','verify_parity.py'],'level3_descent_packet':['verify_twists.py','rank_obstructions.py','verify_mw.py','branch_sieve.py']}
def run(item):
 d,files=item; result=[]
 for f in files:
  t=time.monotonic();log=out/(d+'.'+f+'.log')
  try:
   with log.open('w') as h:
    ret=subprocess.run([sys.executable,f],cwd=root/d,stdout=h,stderr=subprocess.STDOUT,timeout=180).returncode
   result.append({'file':f,'returncode':ret,'seconds':round(time.monotonic()-t,2)})
  except subprocess.TimeoutExpired:result.append({'file':f,'status':'timeout','seconds':round(time.monotonic()-t,2)})
  print(d,result[-1],flush=True)
 return d,result
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 data=dict(pool.map(run,plans.items()))
(out/'replay_status.json').write_text(json.dumps(data,indent=2))
