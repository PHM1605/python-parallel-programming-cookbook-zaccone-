import Pyro4 

uri = input("What is the Pyro uri of the greeting object? ").strip()
name = input("What is your name? ".strip())
server = Pyro4.Proxy("PYRONAME:server") # "server" is the <nameserver>
print(server.welcomeMessage(name))
