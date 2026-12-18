"""Offline verification for the core archive, without optional prediction data."""
from pathlib import Path
import json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'scripts'))
import reproduce
from verify_additional import summary_checks

def main():
    results=[reproduce.check_metric_level(),reproduce.check_release_audit_tables(),reproduce.check_figure_sources()]
    for result in results:
        if result['status']!='PASS':raise ValueError(result)
    print(json.dumps({'checks':results,'additional':summary_checks()},indent=2,default=int))

if __name__=='__main__':main()
