import subprocess
import os

want = input("Хотите очистить историю bash/zsh? [y/n]: ")

shell = os.environ.get("SHELL", "")

if want == "y":
    
    if "bash" in shell:
        cm = "history -c && > ~/.bash_history"
        subprocess.run(cm, shell=True)
        print("История Bash очищена")
    

    elif "zsh" in shell:
        cm = "echo \"\" > ~/.zsh_history"
        subprocess.run(cm, shell=True)
        print("История Zsh очищена")

    else:
        print("Неизвестная shell")
        print("История не очищена")

want2 = input("Хотите очистить буфер обмена? [y/n]: ")

if want2 == "y":
    result = subprocess.run("echo $XDG_SESSION_TYPE", shell=True, capture_output=True, text=True)
    graphics_serv = result.stdout.strip()
    
    if graphics_serv == "wayland":
        subprocess.run(["wl-copy", "-c"])

    else:
        subprocess.run(["xsel", "--clipboard", "--clear"])
    
    print("Буфер обмена очищен")

print("Перезапуск терминала...")
subprocess.run("exec $SHELL", shell = True)
