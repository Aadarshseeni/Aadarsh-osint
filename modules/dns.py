import dns.resolver

def run(domain):
    data = {}

    for record in ['A', 'MX', 'NS']:
        try:
            answers = dns.resolver.resolve(domain, record)
            data[record] = [str(r) for r in answers]
        except:
            data[record] = []

    return data
