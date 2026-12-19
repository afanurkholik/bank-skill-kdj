"""python3 run.py plan.json  -> render pakai vedit dengan build_base per segmen (hemat memori)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vedit, build_base
vedit.build_base = build_base.build_base
vedit.render(sys.argv[1])
