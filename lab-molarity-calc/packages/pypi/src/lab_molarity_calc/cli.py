import argparse, json
from .core import calc_molarity, calc_dilution, analyze_sequence
def main():
    p = argparse.ArgumentParser(description="Lab solution molarity & dilution calculator. For laboratory research use only.")
    sub = p.add_subparsers(dest="cmd")
    m = sub.add_parser("molarity"); m.add_argument("--mass", type=float, required=True); m.add_argument("--volume", type=float, required=True); m.add_argument("--mw", type=float, required=True)
    d = sub.add_parser("dilution"); d.add_argument("--c1", type=float, required=True); d.add_argument("--c2", type=float, required=True); d.add_argument("--v2", type=float, required=True)
    s = sub.add_parser("sequence"); s.add_argument("--seq", type=str, required=True)
    args = p.parse_args()
    if args.cmd == "molarity": print(json.dumps(calc_molarity(args.mass, args.volume, args.mw), indent=2))
    elif args.cmd == "dilution": print(json.dumps(calc_dilution(args.c1, args.c2, args.v2), indent=2))
    elif args.cmd == "sequence": print(json.dumps(analyze_sequence(args.seq), indent=2))
    else: p.print_help()
