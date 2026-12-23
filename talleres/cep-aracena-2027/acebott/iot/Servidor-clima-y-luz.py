# ACEBOTT ESP32 Plus y shield 9 en 1. MicroPython, modo de carga.
import dht
import json
import machine
import network
import socket
import time
from binascii import hexlify

# Cambia la clave para cada grupo antes de la clase.
red = 'Aula-' + hexlify(machine.unique_id()[-3:]).decode()
clave = 'CambiaEstaClave26'
pagina = """<!doctype html>
<html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clima y luz · ESP32</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#edf3f1;color:#123933;font:1rem system-ui,sans-serif}
main{width:min(94%,650px);margin:7vh auto;padding:12px}
header,section,label{display:flex;align-items:center;justify-content:space-between;gap:12px}
header{flex-wrap:wrap;font-size:.88rem}h1{font-size:clamp(2rem,7vw,3rem);letter-spacing:-.05em;margin:24px 0}
article{background:white;border-radius:20px;padding:clamp(14px,4vw,27px);flex:1}
article strong{display:block;font-size:clamp(1.7rem,6vw,3rem);margin-top:12px}
article:first-child{border-top:5px solid #e79947}article+article{border-top:5px solid #4295bb}
aside{background:#113e38;color:white;padding:26px;border-radius:20px;margin-top:16px}
input{width:100%;margin:24px 0 12px;accent-color:#88e6bd;cursor:pointer}
output{font-size:1.55rem;font-weight:650}i{display:inline-block;width:17px;height:17px;border-radius:50%;background:#ff493f;margin-right:10px;vertical-align:middle}
small{color:#bbdcd3}footer{margin-top:18px;font-size:.9rem}button{border:1px solid #a7ccc2;border-radius:9px;background:transparent;color:white;padding:9px 14px;cursor:pointer}
</style>
<main>
<header><b>ESP32 · Shield 9 en 1</b><span id="estado" role="status">Conectando…</span></header>
<h1>Clima y luz</h1>
<section><article>Temperatura<strong id="temp">— °C</strong></article><article>Humedad<strong id="hum">— %</strong></article></section>
<aside><label for="nivel"><span><i id="led"></i>LED rojo</span><output id="valor">0 %</output></label>
<input id="nivel" type="range" min="0" max="100" value="0" disabled>
<section><small id="pwm">GPIO19 · PWM</small><button id="apagar" disabled>Apagar</button></section></aside>
<footer id="info"></footer></main>
<script>
const el = id => document.getElementById(id);
const demo = location.protocol === "file:";
const barra = el("nivel");
let ocupado = false, pendiente = null, ajustando = false;
function mostrar(n) {
  barra.value = n;
  el("valor").textContent = n + " %";
  el("led").style.opacity = 0.13 + n / 115;
  el("led").style.boxShadow = "0 0 " + n / 4 + "px #ff5544";
}
async function actualizar() {
  if (ocupado) return;
  ocupado = true;
  const cambio = pendiente;
  pendiente = null;
  try {
    let datos;
    if (demo) {
      datos = {t:23, h:54, led:Number(barra.value)};
    } else {
      const respuesta = await fetch(cambio === null ? "/datos" : "/led?v=" + cambio,
        {method:cambio === null ? "GET" : "POST", cache:"no-store", signal:AbortSignal.timeout(4500)});
      if (!respuesta.ok) throw Error();
      datos = await respuesta.json();
    }
    el("temp").textContent = (datos.t ?? "—") + " °C";
    el("hum").textContent = (datos.h ?? "—") + " %";
    el("estado").textContent = demo ? "Simulación local" : "ESP32 conectada";
    el("info").textContent = demo ? "Datos de ejemplo. El deslizador simula el LED en pantalla." :
      datos.t === null ? "DHT11 sin lectura. Reintentando…" : "DHT11 · Última consulta " + new Date().toLocaleTimeString();
    if (!ajustando && pendiente === null) mostrar(datos.led);
    el("pwm").textContent = "GPIO19 · PWM " + Math.floor(datos.led * 1023 / 100) + " / 1023";
    barra.disabled = el("apagar").disabled = false;
  } catch {
    el("estado").textContent = "Sin conexión";
    el("info").textContent = "Comprueba la red de la placa. Reintentando…";
    el("temp").textContent = "— °C";
    el("hum").textContent = "— %";
    el("pwm").textContent = "Brillo sin confirmar";
  } finally {
    ocupado = false;
    if (pendiente !== null) actualizar();
  }
}
barra.oninput = () => { ajustando = true; mostrar(Number(barra.value)); };
function enviar(n) {
  ajustando = false;
  mostrar(n);
  pendiente = n;
  actualizar();
}
barra.onchange = () => enviar(Number(barra.value));
el("apagar").onclick = () => enviar(0);
mostrar(0);
actualizar();
setInterval(actualizar, 3000);
</script></html>
""".encode('utf-8')

def atender(metodo, ruta, sensor, led, estado):
    if metodo == 'GET' and ruta == '/':
        return '200 OK', 'text/html', pagina
    if metodo == 'POST' and ruta.startswith('/led?v='):
        valor = ruta[7:]
        if not (1 <= len(valor) <= 3 and valor.isdigit() and int(valor) <= 100):
            return '400 Bad Request', 'text/plain', b'Brillo fuera de rango'
        brillo = int(valor)
        led.duty(brillo * 1023 // 100)
        estado['led'] = brillo
    elif metodo != 'GET' or ruta != '/datos':
        return '404 Not Found', 'text/plain', b'Ruta desconocida'

    ahora = time.ticks_ms()
    if estado['ultimo'] is None or time.ticks_diff(ahora, estado['ultimo']) >= 3000:
        estado['ultimo'] = ahora
        try:
            sensor.measure()
            estado['t'] = sensor.temperature()
            estado['h'] = sensor.humidity()
        except OSError:
            estado['t'] = estado['h'] = None
    datos = {k: estado[k] for k in ('t', 'h', 'led')}
    return '200 OK', 'application/json', json.dumps(datos).encode()

def iniciar():
    sensor = dht.DHT11(machine.Pin(17))
    led = machine.PWM(machine.Pin(19), freq=1000, duty=0)
    estado = {'ultimo': None, 't': None, 'h': None, 'led': 0}
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    ap.config(essid=red, authmode=network.AUTH_WPA2_PSK, password=clave)
    servidor = socket.socket()
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((ap.ifconfig()[0], 80))
    servidor.listen(4)
    print('Red WiFi:', red, 'Panel: http://' + ap.ifconfig()[0] + '/')
    try:
        while True:
            cliente, origen = servidor.accept()
            try:
                cliente.settimeout(2)
                solicitud = b''
                while b'\r\n\r\n' not in solicitud and len(solicitud) < 4096:
                    parte = cliente.recv(512)
                    if not parte:
                        break
                    solicitud += parte
                if b'\r\n\r\n' not in solicitud:
                    continue
                metodo, ruta, version = solicitud.split(b'\r\n', 1)[0].decode().split()
                codigo, tipo, cuerpo = atender(metodo, ruta, sensor, led, estado)
                cabecera = ('HTTP/1.1 %s\r\nContent-Type: %s; charset=utf-8\r\n'
                            'Content-Length: %d\r\nCache-Control: no-store\r\n'
                            'Connection: close\r\n\r\n') % (codigo, tipo, len(cuerpo))
                cliente.write(cabecera.encode())
                cliente.write(cuerpo)
            except (OSError, ValueError) as error:
                print('Consulta interrumpida:', error)
            finally:
                cliente.close()
    finally:
        servidor.close()
        led.deinit()
        machine.Pin(19, machine.Pin.OUT).value(0)
        ap.active(False)

iniciar()
