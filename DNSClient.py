import dns.resolver

local_host_ip = '127.0.0.1'  # local ip
real_name_server = '8.8.8.8' # google dns

domainList = ['example.com.','safebank.com.','google.com.','nyu.edu.','legitsite.com.']

def query_local_dns_server(domain, question_type):
    r = dns.resolver.Resolver()
    r.nameservers = [local_host_ip]
    try:
        ans = r.resolve(domain, question_type)
        return ans[0].to_text()
    except:
        return "error"

def query_dns_server(domain, question_type):
    r = dns.resolver.Resolver()
    r.nameservers = [real_name_server]
    try:
        ans = r.resolve(domain, question_type)
        return ans[0].to_text()
    except:
        return "error"

def compare_dns_servers(domainList, question_type):
    for d in domainList:
        local_ip = query_local_dns_server(d, question_type)
        public_ip = query_dns_server(d, question_type)
        if local_ip != public_ip:
            return False
    return True

def local_external_DNS_output(question_type):
    print("Local DNS Server:")
    for d in domainList:
        print(d, "=", query_local_dns_server(d, question_type))
    print("\nPublic DNS Server:")
    for d in domainList:
        print(d, "=", query_dns_server(d, question_type))

def exfiltrate_info(domain, question_type):
    return query_local_dns_server(domain, question_type)

if __name__ == '__main__':
    question_type = 'A'
    result = compare_dns_servers(domainList, question_type)
    print("Compare:", result)
    print("nyu.edu =", query_local_dns_server('nyu.edu.', question_type))
