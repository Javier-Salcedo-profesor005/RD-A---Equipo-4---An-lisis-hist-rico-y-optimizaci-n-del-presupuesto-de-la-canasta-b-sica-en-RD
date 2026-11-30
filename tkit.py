import tkinter
from funciones import ve20,ve22,ve24,ve26,solu

vent = tkinter.Tk()
vent.title("Informe de Canasta basica")
vent.geometry("700x40")
vent.minsize(700,400)
vent.maxsize(700,400)
vent.iconbitmap("python.ico")
vent.configure(bg="#52734D")



fr = tkinter.Frame(vent,bg="#6BE217", )
fr.configure(width="400",height="320")
fr.place(x= 10, y= 130)

txt = tkinter.Text(fr, width=52, height= 16,wrap="word",bg="#9CE667")
txt.pack()
txt.insert("1.0", "El aumento de los precios de los productos de primera necesidad representa un desafío para las familias dominicanas, especialmente para aquellas con ingresos limitados. Cuando el costo de los alimentos aumenta y los ingresos no crecen en la misma proporción, disminuye el poder adquisitivo de los hogares y se dificulta cubrir sus necesidades básicas. Aunque existen registros históricos de precios y del costo de la canasta familiar, la información suele encontrarse dispersa en diferentes fuentes y períodos. Esto dificulta identificar cuáles productos han experimentado mayores aumentos, cuánto ha cambiado el gasto necesario para adquirirlos y cómo estas variaciones afectan la planificación del presupuesto familiar.")
txt.config(state="disabled")

bofr = tkinter.Frame(vent,width="190",height="280",bg="#A9E180")
bofr.place(x=480,y=100)

botsolu = tkinter.Button(width="20",height="2",text="Solucion")
botsolu.config(command=lambda:solu())
botsolu.place(x= 500, y= 320)

bot2026 = tkinter.Button(width="20",height="2",text="DOC 2026")
bot2026.config(command=lambda:ve26(vent))
bot2026.place(x= 500, y= 265)

bot2024 = tkinter.Button(width="20",height="2",text="DOC 2024")
bot2024.config(command=lambda:ve24(vent))
bot2024.place(x= 500, y= 215)

bot2022 = tkinter.Button(width="20",height="2",text="DOC 2022")
bot2022.config(command=lambda:ve22(vent))
bot2022.place(x= 500, y= 165)

bot2020 = tkinter.Button(width="20",height="2",text="DOC 2020")
bot2020.config(command=lambda:ve20(vent))
bot2020.place(x= 500, y= 115)

titulofr = tkinter.Frame(vent,width= 600, height= 50)
titulofr.place(x=22, y= 10)
titlb = tkinter.Label(titulofr,width= 75, height= 4, font=("Verdana",10,"underline"), wraplength= 350, text="Análisis histórico de la canasta básica y optimización del presupuesto alimentario de los hogares dominicanos.", bg="#A8E17F", fg="black")
titlb.pack()

pblabel =  tkinter.Label(vent,text= "Problematica a Tratar",font=("Verdana",10,"underline"), bg="#A8E17F")
pblabel.place(x= 15, y= 100)
vent.mainloop()
