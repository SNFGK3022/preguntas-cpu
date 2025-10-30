import flet as ft

def main(page: ft.Page):
    page.title = "Reto: Decisiones interactivas"
    page.window_width = 420
    page.window_height = 720
    
    estado = {"actual": "inicio"} 
    
    # usar un contenedor mutable para que las funciones anidadas puedan modificarlo
    puntos = {"value": 0}
    
    titulo = ft.Text("Cuestionario CPUs ", size=22, weight="bold")
    texto = ft.Text("", size=18)
    # mostrador de puntaje en la interfaz
    puntaje_text = ft.Text(f"Puntos: {puntos['value']}", size=18)
    imagen = ft.Image(src="", width=280, height=180, fit=ft.ImageFit.CONTAIN, visible=False)
    
    btn_si  = ft.ElevatedButton("Verdadero")
    btn_no  = ft.ElevatedButton("Falso")
    btn_reset= ft.ElevatedButton("Reiniciar", icon=ft.Icons.REFRESH)
    botones = ft.Row([btn_si, btn_no], alignment = ft.MainAxisAlignment.CENTER, spacing=20)
    
    def mostrar_inicio():
        estado["actual"] = "inicio"
        page.bgcolor = None
        texto.value = "¿El primer procesador fue el Intel 4004?"
        imagen.visible = False
        btn_si.visible = True
        btn_no.visible = True
        page.update()
        
    def a_pregunta2_si():
        estado["actual"] = "p2_si"
        texto.value = "¿La mayoria de los procesadores fueron hechos por intel?"
        imagen.visible = False
        page.update()
        
    def a_pregunta3_si():
        estado["actual"] = "p3_si"
        texto.value = "¿Intel 15ª es uno de los primeros en salir de todos?"
        imagen.visible = False
        page.update()
        
    def a_pregunta4_si():
        estado["actual"] = "p4_si"
        texto.value = "¿los procesadores 8086 y 8088 fueron sacados 1 año uno del otro?"
        imagen.visible = False
        page.update()
        
    def a_pregunta5_si():
        estado["actual"] = "p5_si"
        texto.value = "¿AMD K5 fue el primer procesador importante no fabricado por Intel?"
        imagen.visible = False
        page.update()
        
    def a_pregunta6_si():
        estado["actual"] = "p6_si"
        texto.value = "¿Federico Faggin fue el creador de los primeros procesadores de intel?"
        imagen.visible = False
        page.update()
        
    def a_pregunta7_si():
        estado["actual"] = "p7_si"
        texto.value = "¿Intel Pentium fue el primer procesador de gama media?"
        imagen.visible = False
        page.update()
        
    def a_pregunta8_si():
        estado["actual"] = "p8_si"
        texto.value = "¿Intel Core i7 fue uno de los peores procesadores?"
        imagen.visible = False
        page.update()
        
    def a_pregunta9_si():
        estado["actual"] = "p9_si"
        texto.value = "¿el procesador Intel Core i9 fue de gama baja?"
        imagen.visible = False
        page.update()
        
    def a_pregunta10_si():
        estado["actual"] = "p10_si"
        texto.value = "Intel fue uno de los mejores fabricantes de procesadores"
        imagen.visible = False
        page.update()
        
    def final_bueno():
        estado["actual"] = "final_bueno"
        texto.value = f"has finalizado el reto con exito, este es tu puntaje final: {puntos['value']}"
        page.bgcolor = ft.Colors.GREEN_100
        btn_si.visible = False
        btn_no.visible = False
        page.update()
        
    
    def on_si(e):
        if estado["actual"] == "inicio":
            a_pregunta2_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p2_si":
            a_pregunta3_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p3_si":
            a_pregunta4_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p4_si":
            a_pregunta5_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p5_si":
            a_pregunta6_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p6_si":
            a_pregunta7_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p7_si":
            a_pregunta8_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p8_si":
            a_pregunta9_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p9_si":
            a_pregunta10_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p10_si":
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
            final_bueno()
        
    def on_no(e):
        if estado["actual"] == "inicio":
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
            a_pregunta2_si()
        elif estado["actual"] == "p2_si":
            a_pregunta3_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p3_si":
            a_pregunta4_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p4_si":
            a_pregunta5_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p5_si":
            # respuesta 'Falso' en la pregunta 5 -> avanzar a la siguiente pregunta
            a_pregunta6_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p6_si":
            # 'Falso' en pregunta 6: avanzar a la pregunta 7 y penalizar
            a_pregunta7_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p7_si":
            # 'Falso' en pregunta 7: avanzar a la pregunta 8 y penalizar
            a_pregunta8_si()
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        
        elif estado["actual"] == "p8_si":
            a_pregunta9_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
            
        elif estado["actual"] == "p9_si":
            a_pregunta10_si()
            puntos["value"] += 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
        elif estado["actual"] == "p10_si":
            # 'Falso' en la última pregunta: finalizar con penalización
            puntos["value"] -= 1
            puntaje_text.value = f"Puntos: {puntos['value']}"
            puntaje_text.update()
            final_bueno()
        else:
            # rama por defecto para depuración: si no coincide ninguna condición
            page.snack_bar = ft.SnackBar(ft.Text(f"Estado actual: {estado['actual']} (on_no no reconoció la pregunta)"))
            page.snack_bar.open = True
            page.update()
            
    def on_reset(e):
        # resetear puntaje y estado
        puntos["value"] = 0
        puntaje_text.value = f"Puntos: {puntos['value']}"
        puntaje_text.update()
        mostrar_inicio()
        
    btn_si.on_click = on_si
    btn_no.on_click = on_no
    btn_reset.on_click = on_reset
    
    page.add(ft.Column([titulo, puntaje_text, texto, imagen, botones, btn_reset], alignment=ft.MainAxisAlignment.START, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=16, expand=True))
    
    mostrar_inicio()
ft.app(target=main)
