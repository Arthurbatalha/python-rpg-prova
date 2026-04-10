import time

def texto_animado(label, texto, delay=0.03):
    label.config(text="")
    for i in range(len(texto) + 1):
        label.config(text=texto[:i])
        label.update()
        time.sleep(delay)