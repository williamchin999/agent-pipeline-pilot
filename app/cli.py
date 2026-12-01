import argparse, json, sys
from .calc import add, subtract, multiply

OPS = {"add": add, "subtract": subtract, "multiply": multiply}

def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="pilot-app", description="Tiny demo app driven by the verification skill")
    p.add_argument("op", choices=sorted(OPS))
    p.add_argument("a", type=float)
    p.add_argument("b", type=float)
    args = p.parse_args(argv)
    result = OPS[args.op](args.a, args.b)
    print(json.dumps({"op": args.op, "a": args.a, "b": args.b, "result": result}))
    return 0

if __name__ == "__main__":
    sys.exit(main())
