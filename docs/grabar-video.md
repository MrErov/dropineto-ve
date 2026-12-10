# Guía para grabar el video — DropiNeto VE

> **Duración objetivo:** 54–58 segundos
> **Formato:** MP4 o MOV, máximo 1080p
> **Audio:** Español claro, sin música con derechos

---

## Opción 1: Xbox Game Bar (Windows, gratis)

1. Abre el dashboard en Chrome/Edge:
   ```
   file:///C:/Users/hp/Desktop/Proyectos/dropineto-ve/artifacts/dashboard.html
   ```

2. Presiona `Win + G` para abrir Game Bar

3. Haz clic en el botón de grabación (círculo)

4. Sigue el guion mientras grabas

5. Presiona `Win + Alt + R` para detener

6. El video se guarda en `C:\Users\hp\Videos\Captures`

---

## Opción 2: OBS Studio (gratis, más control)

1. Descarga OBS: https://obsproject.com/

2. Configura:
   - Resolución: 1920x1080
   - FPS: 30
   - Formato: MP4

3. Añade fuente "Captura de ventana" → Chrome con el dashboard

4. Añade fuente "Entrada de audio" → tu micrófono

5. Graba siguiendo el guion

---

## Opción 3: Solo subtítulos (sin voz)

Si no quieres narrar:
1. Graba la pantalla con Game Bar
2. Añade subtítulos con cualquier editor (CapCut, Clipchamp)
3. Los subtítulos siguen el guion

---

## Guion de grabación (60 segundos)

### Escena 1 (0–8s): El problema
**Visual:** Dashboard con PED-1042 resaltado en rojo
**Dices:** "Este pedido de 60 dólares parece rentable. Después de comisión, envío, devolución e impuestos, pierde 2,60."

### Escena 2 (8–18s): La solución
**Visual:** Dashboard completo con KPIs
**Dices:** "DropiNeto VE usa Claude conectado al MCP oficial de Dropi para decirte cuánto te queda neto de verdad."

### Escena 3 (18–30s): La decisión
**Visual:** Tabla con decisiones
**Dices:** "Le preguntas: ¿qué pedidos me conviene despachar? Claude consulta la huella del comprador; el motor clasifica: verde despachar, amarillo revisar, rojo no despachar."

### Escena 4 (30–42s): El riesgo
**Visual:** Detalle PED-1042 con desglose
**Dices:** "Este pedido tiene 30% de probabilidad de entrega. El margen bruto parece positivo, pero el margen neto es negativo. Sin DropiNeto, lo despachas y pierdes plata."

### Escena 5 (42–52s): Cierre fiscal
**Visual:** Sección fiscal del dashboard
**Dices:** "A fin de mes, genera el borrador de cierre fiscal con IVA, ISLR y municipal para revisar con tu contador."

### Escena 6 (52–60s): Cierre
**Visual:** Logo + tagline
**Dices:** "DropiNeto no te dice cuánto vendiste. Te dice cuánto te quedó."

---

## Checklist pre-grabación

- [ ] Dashboard abierto en pantalla completa (F11)
- [ ] Zoom del navegador al 100% o 110%
- [ ] Micrófono funcionando
- [ ] Sin notificaciones emergentes
- [ ] Guion impreso o en segunda pantalla
- [ ] "Datos simulados" visible en el dashboard

## Checklist post-grabación

- [x] Duración: 54 segundos (máximo 60)
- [x] Audio claro (voz TTS `es-VE-SebastianNeural`)
- [x] Dashboard legible
- [x] Sin PII de compradores
- [x] Formato MP4 (H.264 + AAC)
- [x] 2,0 MB (máximo 200 MB)

---

## Declaración para el video (obligatoria)

Al inicio o al final, debe aparecer:
> "Demo con datos simulados. El MCP de Dropi está conectado y probado."

---

## Nombre del archivo

```
artifacts/dropineto-demo-60s-final.mp4
```

### Render reproducible

```powershell
# Voz: Microsoft Edge TTS (es-VE-SebastianNeural) sobre docs/video-script.md
# MP3 y SRT en artifacts/. El fondo es la captura completa 1920x2300.
ffmpeg -loop 1 -i artifacts/dashboard-video-bg.png `
  -i artifacts/dropineto-voiceover.mp3 `
  -vf "crop=1920:1600:0:0,crop=1920:1080:0:'if(lt(t,38),0,if(lt(t,45),(t-38)/7*(ih-oh),ih-oh))',subtitles=artifacts/subtitulos.srt:force_style='FontName=Arial,FontSize=11,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,Outline=1,Shadow=1,MarginV=30,Bold=1'" `
  -c:v libx264 -t 60 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest `
  -y artifacts/dropineto-demo-60s-final.mp4
```

El paneo baja al cierre fiscal entre los segundos 38 y 45. El respaldo con la voz anterior de ElevenLabs está en `artifacts/dropineto-demo-60s-elevenlabs.mp4`; el primer corte estático, en `artifacts/dropineto-demo-60s-static.mp4`.