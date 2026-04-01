from modules import dns, whois

def run_all(target):
    results = {}

    print("[*] Running DNS module...")
    results['dns'] = dns.run(target)

    print("[*] Running WHOIS module...")
    results['whois'] = whois.run(target)

    return results
