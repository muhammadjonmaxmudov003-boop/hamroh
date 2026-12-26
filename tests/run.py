# Run every test and give one verdict. Usage: python tests/run.py
import glob,os,re,subprocess,sys,tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
OLD={"t3.py","t4.py","t5.py"}  # written for screens that no longer exist
bad=[]
for f in sorted(glob.glob(os.path.join(HERE,"t*.py"))):
    n=os.path.basename(f)
    if n in OLD: continue
    try:
        r=subprocess.run([sys.executable,f],capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=280,env={**os.environ,"PYTHONUTF8":"1"})
        out=r.stdout;err=r.stderr;why=[] if r.returncode==0 else ["stopped with code %d"%r.returncode]
    except subprocess.TimeoutExpired:
        out=err="";why=["took too long"]
    # page errors count; a blocked outside picture or site does not
    for line in re.findall(r"^ERR (\[.*\])$",out,re.M):
        if re.sub(r"'Failed to load resource:[^']*'|[\[\], ]","",line): why.append("page errors: "+line[:160])
    if re.search(r"^BAD \[.+\]$",out,re.M): why.append("failed checks: "+re.search(r"^BAD .*$",out,re.M).group(0)[:160])
    if re.search(r"(^|\s)XX(\s|$)",out): why.append("XX in the output")
    print(("FAIL " if why else "ok   ")+n+("  "+"; ".join(why) if why else ""),flush=True)
    if why:
        bad.append(n)
        # nega yiqilganini koʻrish uchun toʻliq chiqishni saqlaymiz
        log=os.path.join(tempfile.gettempdir(),"hamroh-"+n+".log")
        with open(log,"w",encoding="utf-8") as h: h.write(out+"\n"+err)
        print("     log:",log,flush=True)
print("skipped (outdated):",", ".join(sorted(OLD)))
print("RESULT:", "FAIL "+", ".join(bad) if bad else "PASS")
sys.exit(1 if bad else 0)
