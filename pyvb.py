import os

def evac():                     #this function will clear all vbscripts in the CWD
    for i in os.listdir():
        if i.endswith("vbs"):
            os.unlink(i)

def help():
    print('''
=====================================================================
                Currently can only simulate keypress.

1) initialize: <name> = pyvb.sendkeys(string, start_delay, delay)

2) call      : <name>.generate() -> returns string with vb code.
=====================================================================
''')


class sendkeys:
    def __init__(self,string,start_delay,delay):
      self.utri = string
      self.tri = f'set wshShell = wscript.CreateObject("Wscript.Shell")\nwscript.sleep {start_delay*1000}'
      self.del_ = int(delay*1000)
      self.splchar = ["\n", ")", "(", "{", "}"]

    def generate(self):
        for i in self.utri:
            if i == '"':
                i = self.replace('"', "'")
            if(i not in self.splchar):
                self.sndkey(key_=i)
            elif(i in self.splchar):
                self.spcl(i)
        return self.tri

    def sndkey(self, key_):
        self.tri+=f'\nwshShell.sendkeys "{key_}"'
        self.tri+=f'\nwscript.sleep {self.del_}'

    def spcl(self,char):
        if char != "\n":            
            self.tri+='\nwshShell.sendkeys "{' + char + '}"'
            self.tri+=f'\nwscript.sleep {self.del_}'
        else:
            self.tri+='\nwshShell.sendkeys "{enter}"'
            self.tri+=f'\nwscript.sleep {self.del_}'

    def replace(self,ar1,ar2):
        ar1 = ar2
        return ar1

    def execute(self):
        with open("vbks.vbs", "w") as gg:
            gg.write(self.generate())
            gg.close()
        os.system("start vbks.vbs")

class messagebox:
    def __init__(self, message, button=0, title="title"):
        self.msg = message
        self.but = button
        self.titl=title

        self.args = [self.msg,self.but,self.titl] 

    def drawbox(self):
        drx = f'mbox = Msgbox("{self.msg}",{self.ButtonCodes(self.but)},"{self.titl}")'
        return drx

    def ButtonCodes(self,code):
        self.vbOK = 0
        self.vbOKCANCEL = 1
        self.vbARI = 2
        self.vbYNC = 3
        self.vbYESNO = 4
        self.vbRC = 5

        arr = {"vbOK":self.vbOK, "vbOKCANCEL":self.vbOKCANCEL, "vbARI":self.vbARI, "vbYNC":self.vbYNC, "vbYESNO":self.vbYESNO, "vbRC":self.vbRC}
        for i in arr:
            if i == code:
                break
        return arr[i]

    def execute(self):
        with open("box.vbs", "w") as dd:
            dd.write(self.drawbox())
            dd.close()
        os.system("start box.vbs")
