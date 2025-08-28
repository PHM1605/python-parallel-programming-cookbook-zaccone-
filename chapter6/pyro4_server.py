# python -m Pyro4.naming
# python pyro4_server.py
# python pyro4_client.py
import Pyro4

class Server(object):
  @Pyro4.expose 
  def welcomeMessage(self, name):
    return ("Hi welcome " + str(name))
  
def startServer():
  server = Server()
  daemon = Pyro4.Daemon() # the Manager
  nameserver = Pyro4.locateNS()
  uri = daemon.register(server)
  nameserver.register("server", uri)
  print("Ready. Object uri =", uri)
  daemon.requestLoop()

if __name__ == "__main__":
  startServer()
