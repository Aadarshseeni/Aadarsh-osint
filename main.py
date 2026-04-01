import argparse
import json
from core.engine import run_all

def main():
    parser = argparse.ArgumentParser(description="Aadi OSINT Framework")
    parser.add_argument("--target", required=True, help="Target domain")

    args = parser.parse_args()
    target = args.target

    print("\n==========================")
    print(f"[+] Target: {target}")
    print("==========================\n")

    results = run_all(target)

    print("\n[+] Final Results:\n")
    print(json.dumps(results, indent=4, sort_keys=True))

    with open("output/result.json", "w") as f:
        json.dump(results, f, indent=4)

    print("\n[+] Results saved to output/result.json")

if __name__ == "__main__":
    main()
