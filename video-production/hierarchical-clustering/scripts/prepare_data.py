import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, "gen_diagrams.py")], check=True)
subprocess.run([sys.executable, os.path.join(here, "gen_nine_tree.py")], check=True)
print("prepare_data done")
