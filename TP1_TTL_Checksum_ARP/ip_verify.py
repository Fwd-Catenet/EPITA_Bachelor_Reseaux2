def ip_verify(ip):
    chiffres = "0123456789"
    if "/" in ip:
        decoupage = ip.split("/")
        if len(decoupage) != 2:
            return False
        adresse_ip = decoupage[0]
        cidr_str = decoupage[1]
        if cidr_str == "":
            return False
        for car in cidr_str:
            if car not in chiffres :
                return False
        cidr = int(cidr_str)
        if cidr < 0 or cidr > 32:
            return False

    else:
        adresse_ip = ip
    octets = adresse_ip.split(".")
    if len(octets) != 4:
        return False
    for octet in octets:
        valeur_str = octet
        if valeur_str == "":
            return False
        for car in valeur_str:
            if car not in chiffres:
                return False
        valeur = int(valeur_str)
        if valeur < 0 or valeur > 255:
            return False                
    return True
