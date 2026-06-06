import click
import webbrowser as web
import os
print("Avvio Dev Mode")
@click.command()
@click.option('--ip',is_flag=True,help="IP pc ")
@click.option('--ping',type=str,help="Ping test : PBR --ping google.com ")
@click.option('--url',type=str,help="Enter the URL you whant")
@click.option('--browser',is_flag=True,help="Open your default Browser")
@click.option("--reboot",is_flag=True,help="Reboot system ")
@click.option("--shutdown",is_flag=True,help="Shutdown system")
@click.option("--sysmanager",is_flag=True,help="Open System Manager ")

def remote(browser,reboot,shutdown,sysmanager,url,ping,ip):
    def mydesktop():
        if os.environ.get('KDE_FULL_SESSION') == 'true':
            return 'KDE'
        elif os.environ.get('GNOME_DESKTOP_SESSION_ID') == 'true':
            return 'GNOME'


    if browser :
       web.open("https://www.google.com/")
    elif reboot:
        os.system('sudo reboot now')
    elif shutdown:
        os.system('sudo shutdown -h now   ')
    elif ping :
        os.system((f"ping {ping}"))
    elif ip:
        os.system("ip a")
    elif url :
        web.open(f"https://{url}")
    elif sysmanager:
        desktop = mydesktop()
        if desktop == 'KDE':
            try:
                os.system('plasma-systemmonitor')
            except : os.system('ksysguard')
        elif desktop  == 'GNOME':
            try:
                os.system('gnome-system-monitor')
            except: print('Error: No GNOME Desktop')
if __name__ == '__main__':
    remote()
