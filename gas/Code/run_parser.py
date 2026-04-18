from opdracht.Code.app import App

invoer = """
shot melk 10 2030 5 1
honing 10 2030 5 1
gebruiker John Doe john@doe.com
werknemer Jane Doe 5
start 3
1 bestel john@doe.com melk honing 2026 2 16 13 5
3 stock shot melk 4 2030 5 1
"""

app = App()
log = app.run(invoer)

# sla op als html
with open("output.html", "w") as f:
    f.write(log)




