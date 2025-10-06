import pywhatkit
import time
import sys
import argparse

def enviar_whatsapp(numero, mensaje):
    tiempos = [20, 8, 12, 15, 18, 20, 25]  
    
    for wait_time in tiempos:
        try:
            print(f"Probando con {wait_time} segundos")
            
            pywhatkit.sendwhatmsg_instantly(
                phone_no=numero,
                message=mensaje,
                wait_time=wait_time,
                tab_close=True
            )
            
            print(f"✅ Mensaje enviado en {wait_time} segundos")
            return True
            
        except Exception as e:
            error_msg = str(e)
            print(f"⏰ {wait_time}s insuficiente, error: {error_msg[:80]}...")

            if "time" in error_msg.lower() or "wait" in error_msg.lower():
                continue
            else:
                print("❌ Error diferente al tiempo de espera")
                return False
    
    print("❌ Todos los tiempos agotados")
    return False

def main():
    parser = argparse.ArgumentParser(description='Enviar mensaje por WhatsApp')
    parser.add_argument('numero', help='Número de teléfono con código de país')
    parser.add_argument('mensaje', help='Mensaje a enviar')
    
    args = parser.parse_args()
    
    enviar_whatsapp(args.numero, args.mensaje)

if __name__ == "__main__":
    main()