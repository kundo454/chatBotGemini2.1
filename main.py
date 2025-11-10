import sys
from roles import RolesPresent
from chat_service import ChatService
from config import settings


def main():
    print("🤖 Bienvenido a Chatbot Gemini")
    print("Elegí un rol:")
    print("1) Profesor 2) Traductor 3) Programador 4) Asistente")
    opcion = input("> ").strip()

    role_map = {
        "1": RolesPresent.PROFESOR,
        "2": RolesPresent.TRADUCTOR,
        "3": RolesPresent.PROGRAMADOR,
        "4": RolesPresent.ASISTENTE,
    }

    role = role_map.get(opcion, RolesPresent.ASISTENTE)
    chat = ChatService(role=role)

    print("\nComandos:")
    print(":rol profesor|traductor|programador|asistente - Cambia el rol actual")
    print(":reset - Reinicia la conversacion")
    print(":salir - Salir de la aplicacion\n")

    while True:
        user_input = input("🧑 Vos: ").strip()
        if not user_input:
            continue

        if user_input.startswith("rol "):
            nuevo_rol = user_input.split(" ", 1)[1].strip().lower()
            roles_map_text = {
                "profesor": RolesPresent.PROFESOR,
                "traductor": RolesPresent.TRADUCTOR,
                "programador": RolesPresent.PROGRAMADOR,
                "asistente": RolesPresent.ASISTENTE,
            }
            if nuevo_rol in roles_map_text:
                chat.set_role(roles_map_text[nuevo_rol])
                print(f"🎭 Rol cambiado a {nuevo_rol.capitalize()}")
            else:
                print("⚠️ Rol no reconocido.")
            continue

        if user_input == "reset":
            chat.reset()
            print("🧹 Conversación reiniciada!.")
            continue

        if user_input == "salir":
            print("👋 ¡Chau!")
            break

        respuesta = chat.ask(user_input)
        print("🤖 Bot:", respuesta)

if __name__ == "__main__":
    main()
