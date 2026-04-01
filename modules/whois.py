import whois

def run(domain):
    try:
        w = whois.whois(domain)

        return {
            "domain_name": str(w.domain_name),
            "registrar": str(w.registrar),
            "creation_date": str(w.creation_date),
            "expiration_date": str(w.expiration_date),
        }

    except Exception as e:
        return {"error": str(e)}
