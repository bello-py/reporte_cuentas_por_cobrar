import csv
import difflib

nombre_archivo = input("Archivo de ventas: ")

total_pendiente = 0
deudas = []
revisar = []
corregidos = []

with open(nombre_archivo) as archivo:
    lector = csv.reader(archivo)
    next(lector)
    for fila in lector:
        if not any(fila):
            continue
        nombre = fila[0].strip()
        estado = fila[4].strip().lower()
        parecido = difflib.get_close_matches(estado, ["pendiente", "pagado"], n=1, cutoff=0.8)
        if parecido and parecido[0] != estado:
            corregidos.append(nombre + ": " + fila[4].strip() + " -> " + parecido[0])
            estado = parecido[0]
        if estado == "pendiente":
            try:
                total = round(int(fila[2]) * float(fila[3].replace("$", "")), 2)
                deudas.append([nombre, total])
                total_pendiente = total_pendiente + total
            except ValueError:
                motivo = "cantidad o precio no válido: " + fila[2].strip() + " / " + fila[3].strip()
                revisar.append([nombre, motivo])
        elif estado != "pagado":
            revisar.append([nombre, "estado no reconocido: " + fila[4].strip()])

with open("deudas_pendientes.csv", "w", newline="") as salida:
    escritor = csv.writer(salida)
    escritor.writerow(["Nombre", "Debe"])
    escritor.writerows(deudas)
    escritor.writerow(["Total", round(total_pendiente, 2)])

with open("filas_para_revisar.csv", "w", newline="") as salida:
    escritor = csv.writer(salida)
    escritor.writerow(["Nombre", "Motivo"])
    escritor.writerows(revisar)

print("Reporte creado")
print("Estados corregidos automáticamente:")
for item in corregidos:
    print(item)
print("Filas para revisar:", len(revisar), "(ver filas_para_revisar.csv)")