# In these module I'm going to define filter functions
import pandas as pd


# Creamos función para filtración de los datos
def _transform_filtered_data(data):
    data.columns = data.columns.str.replace(r"[ ¿?()$%!,?]", "_", regex=True).str.lower()
    data.columns = data.columns.str.replace(r'_+', "_", regex=True).str.strip()
    return data

def _transform_table_data(data):
    columns_to_drop = [
        "¿Asistencia?", "NºPersonas Asistencia Boda", "¿Vienen con Niños?",
        "Nombres Niños", "¿Intolerancia?", "Intolerancias", "Otras Intolerancias",
        "¿Alergia?", "Alergias", "Mensaje para los Novios", "Fecha de Completado del Formulario"
    ]

    new_filter_data = data.drop(columns=columns_to_drop, errors="ignore")
    new_filter_data.insert(0, "Nombre Completo", new_filter_data["Nombre"] + ' ' + new_filter_data["Apellidos"])
    new_filter_data.drop(columns=["Nombre", "Apellidos"], inplace=True)

    return new_filter_data


# FILTER BY INTOLERANCE REGISTERED AND WHO HAVE IT
def filter_by_intolerance(data) -> list:
    # Filtering the data
    filtered_rows = data.loc[data["¿Intolerancia?"] == "Sí"]

    # We transform the data
    new_filter_data = _transform_filtered_data(filtered_rows)

    # We create a list where is saved the preformat text
    list_of_intolerant = []

    for row in new_filter_data.itertuples():
        list_of_intolerant.append(f"{row.nombre} {row.apellidos} y Acompañante/s {row.nombre_otros_asistentes_a_la_boda} - {row.intolerancias}")

    return list_of_intolerant

def filter_by_allergies(data) -> list:
    # Filtering the data
    filtered_rows = data.loc[data["¿Alergia?"] == "Sí"]

    # We transform the data
    new_filter_data = _transform_filtered_data(filtered_rows)

    # We create a list where is saved the preformat text
    list_of_allergies = []

    for row in new_filter_data.itertuples():
        list_of_allergies.append(f"{row.nombre} {row.apellidos} y Acompañante/s {row.nombre_otros_asistentes_a_la_boda} - {row.alergias}")

    return list_of_allergies

def filter_by_guest_with_kids(data) -> list:
    filtered_rows = data.loc[data["¿Vienen con Niños?"] == "Sí"]

    new_filter_data = _transform_filtered_data(filtered_rows)

    list_of_guest_with_kids = []

    for row in new_filter_data.itertuples():
        list_of_guest_with_kids.append(f"{row.nombre} {row.apellidos} - {row.nombres_niños}")

    return list_of_guest_with_kids

def filter_by_affirmative_assistance(data) -> pd.DataFrame:
    filtered_rows = data.loc[data["¿Asistencia?"] == "Sí"].copy()

    new_filter_data = _transform_table_data(filtered_rows)

    return new_filter_data

def filter_by_negative_assistance(data) -> pd.DataFrame:
    filtered_rows = data.loc[data["¿Asistencia?"] == "No"].copy()

    new_filter_data = _transform_table_data(filtered_rows)

    return new_filter_data

def filter_by_bus_going(data) -> int:
    filtered_rows = data.loc[data["¿Bus de Ida?"] == "Sí"]
    bus_going = filtered_rows["¿Bus de Ida?"]

    guest_number = bus_going.count()

    return guest_number

def filter_by_bus_return(data) -> int:
    filtered_rows = data.loc[data["¿Bus de Vuelta?"] == "Sí"]
    bus_return = filtered_rows["¿Bus de Ida?"]

    guest_number = bus_return.count()

    return guest_number