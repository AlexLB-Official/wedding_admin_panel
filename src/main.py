# We import the necessarie libraries to develop the App
import os

from botocore.docs.bcdoc import style
from dotenv import load_dotenv
from taipy.gui import Gui
import taipy.gui.builder as tgb
from modules.get_form_data import load_data
from modules.filter_csv_data import *
import pandas as pd

# We load the variables hide in our computer
load_dotenv()
password_input = ""
login_error = ""
is_logged_in = False

# Search the password
SECRET_PASSWORD = os.getenv("ADMIN_PASSWORD", "bloqueo_de_seguridad_absoluto_26092026")

def try_login(state):
    # We check if the password introduce by the user is correct
    if state.password_input == SECRET_PASSWORD:
        state.is_logged_in = True
        state.login_error = ""
        state.password_input = ""
    else:
        state.login_error = "Contraseña incorrecta. Inténtalo de nuevo."

def logout(state):
    state.is_logged_in = False

def recharge_data(state):
    # We obtain the actual data
    new_data = load_data()

    # We upload the Main DataFrame
    state.data = new_data

    # We recharge and upload the new highest metrical
    state.num_of_registers = len(new_data)
    state.total_guests = new_data['NºPersonas Asistencia Boda'].sum()

    # We rebuild and upload the message table
    new_message_section = pd.DataFrame({
        "Invitado": data['Nombre'] + ' ' + data["Apellidos"],
        "Mensaje": data["Mensaje para los Novios"]
    })

    state.message_section = message_section.dropna(subset=["Mensaje"])

# Getting data
data = load_data()

# Calculamos el número de registros y asistentes de la boda
num_of_registers = len(data)
total_guests = data['NºPersonas Asistencia Boda'].sum()

# We create a DataFrame with the name of guest and message
message_section = pd.DataFrame({
    "Invitado": data['Nombre'] + ' ' + data["Apellidos"],
    "Mensaje": data["Mensaje para los Novios"]
})

# We drop all na messages
message_section = message_section.dropna(subset=["Mensaje"])

# ****************************
#     Metrics Section App
# ****************************

# Function responsible for create the distinct metrics
def most_important_metrics():
    with tgb.layout(columns="1 1", class_name="assistance_info"):
        with tgb.part(class_name="card"):
            tgb.text("# Formularios recibidos", mode="md")
            tgb.text(f"## {num_of_registers}", mode="md")
        with tgb.part(class_name="card"):
            tgb.text("# Total Invitados confirmados", mode="md")
            tgb.text(f"## {total_guests}", mode="md")

    with tgb.layout(columns="1 1 1", class_name="guest_info"):
        with tgb.part(class_name="card"):
            tgb.text("# Invitados con Intolerancias", mode="md")

            # We obtain the list
            list_of_intolerant = filter_by_intolerance(data)

            # Show the info
            for intolerant in list_of_intolerant:
                tgb.text(f"{intolerant}", mode="md")

            if not list_of_intolerant:
                tgb.text("**No hay invitados con Intolerancias**", mode="md")

        with tgb.part(class_name="card"):
            tgb.text("# Invitados con Alérgias", mode="md")

            # We obtain the list
            list_of_allergic = filter_by_allergies(data)

            # Show the info
            for allergic in list_of_allergic:
                tgb.text(f"{allergic}", mode="md")

            if not list_of_allergic:
                tgb.text("**No hay invitados con Alérgias**", mode="md")

        with tgb.part(class_name="card"):
            tgb.text("# Invitados con Niños", mode="md")

            # We obtain the list
            list_of_guest_with_kids = filter_by_guest_with_kids(data)

            # Show the info
            for guest_with_kids in list_of_guest_with_kids:
                tgb.text(f"{guest_with_kids}", mode="md")

            if not list_of_guest_with_kids:
                tgb.text("**No hay invitados con Niños**", mode="md")
    with tgb.layout(columns="1 1", class_name="bus_info"):
        with tgb.part(class_name="card"):
            tgb.text("# NºInvitados Bus de Ida", mode="md")
            tgb.text("## {filter_by_bus_going(data)}", mode="md")
        with tgb.part(class_name="card"):
            tgb.text("# NºInvitados Bus de Vuelta", mode="md")
            tgb.text("## {filter_by_bus_return(data)}", mode="md")

# ****************************
#     Table Section App
# ****************************

def assistance_tables():
    with tgb.layout(columns="1 1", class_name="assistance_info_tables"):
        with tgb.part(class_name="card"):
            tgb.text("# Listado de Invitados que asistirán a la Boda", mode="md")
            tgb.table("{filter_by_affirmative_assistance(data)}")
        with tgb.part(class_name="card"):
            tgb.text("# Listado de Invitados que no asistirán a la Boda", mode="md")
            tgb.table("{filter_by_negative_assistance(data)}")

def couple_wedding_messages():
    tgb.text("# Mensaje para los Novios", mode="md")
    with tgb.part(class_name="card"):
        tgb.table("{message_section}")

# ****************************
#    Container of the Page
# ****************************

# We create the main page
with tgb.Page() as wedding_page:
    # ****************************
    #        Login Screen
    # ****************************

    with tgb.part(render="{not is_logged_in}", class_name="login_panel_container"):
        with tgb.part(class_name="card"):
            tgb.text("## Acceso al Panel", mode="md")

            tgb.input("{password_input}", password=True, label="Contraseña")
            tgb.button("Acceder", on_action=try_login)

            # Error message
            tgb.text("{login_error}", class_name="error_text")

    # ****************************
    #        Login Screen
    # ****************************
    with tgb.part(render="{is_logged_in}"):
        with tgb.part(class_name="container text-center"):
            # Title of the page
            tgb.text("# Información de los **Formularios Completados**", mode="md")

            most_important_metrics()
            assistance_tables()
            couple_wedding_messages()
        with tgb.part(class_name="button_actions"):
            tgb.button("Cerrar sesión", on_action=logout, class_name="btn_logout")
            tgb.button("Recargar Datos", class_name="btn_recharge_data", on_action=recharge_data)


if __name__ == "__main__":
    # We prepare the environment for render
    port = int(os.environ.get("PORT", 5000))

    Gui(page=wedding_page).run(
        debug=True,
        use_reloader=True,
        dark_mode=False,
        watermark="Develop by AlexLB-Official",
        title="Wedding Form Info",
        host="0.0.0.0",
        port=port
    )