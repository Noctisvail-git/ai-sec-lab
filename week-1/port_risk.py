
port_number = int(input("Enter port number: ")) #input from user of port number
    
#dictionary open

ports = [
    {
        'portnumber' : 22, 'risk level' : 'SECURE: Encrypted protocol', 'protocol' : 'SSH' },
    {
        'portnumber' : 443, 'risk level' : 'SECURE: Encrypted protocol', 'protocol' : 'HTTPS'}, 
    {
        'portnumber' : 21, 'risk level' : 'HIGH RISK: Unencrypted traffic', 'protocol' : 'FTP' },
    {
        'portnumber' : 23, 'risk level' : 'HIGH RISK: Unencrypted traffic', 'protocol': 'Telnet'},
    {
        'portnumber' : 80, 'risk level' : 'HIGH RISK: Unencrypted traffic', 'protocol' : 'HTTP' },
    {
        'portnumber' : 3306, 'risk level' : 'RESTRICTED: Database port', 'protocol': 'MySQL'}, 
    {
        'portnumber' :5432, 'risk level' : 'RESTRICTED: Database port', 'protocol' : 'PostgreSQL'},
        
        ]



#end of dictionary
        
found = False

for item in ports:
    if item['portnumber'] == port_number:
        print(f" {item['protocol']} ({port_number}) -> {item['risk level']}")
        found = True
        break

if not found: 
    print("UNKNOWN: Manual review required")













'''if (port == 443 or port == 22):
    print('"SECURE: Encrypted protocol"')
elif( port == 21 or port == 23 or port == 80):
    print ('"HIGH RISK: Unencrypted traffic"')
elif( port == 3306 or port ==5432):
    print ('"RESTRICTED: Database port"')
else:
    print('"UNKNOWN: Manual review required"')'''

