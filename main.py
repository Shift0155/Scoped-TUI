import npyscreen, os, yaml

class App(npyscreen.NPSAppManaged):
    def main(self):
        RootWindow = npyscreen.Form(name="Scope-TUI")
        # testWidget = RootWindow.add(npyscreen.TitleText, name='Test widget')
        
        RootWindow.edit()

def start():
    if not os.path.exists('.\\config.yaml'):
        # firstStartup()
        ...
    else:
        App().run()

if __name__=="__main__":
    start()