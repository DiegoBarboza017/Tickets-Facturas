# generador_tickets.py

# --- CONFIGURACIÓN DEL NEGOCIO ---
print("--- CONFIGURACIÓN DEL TICKET ---")
nombre_negocio = input("Nombre del negocio: ")
rfc_negocio = input("RFC: ")
atendio = input("Nombre del cajero/a: ")

print("\n--- REGISTRO DE VENTA ---")
producto = input("Producto: ")
precio = float(input("Precio: "))
pago_con = float(input("¿Con cuánto pagó el cliente?: "))

# Lógica de cálculo (Vuelto/Cambio)
vuelto = pago_con - precio

# --- IMPRESIÓN DEL TICKET ---
print("\n" + "="*35)
print(f"{nombre_negocio.upper():^35}")
print(f"RFC: {rfc_negocio:^30}")
print(f"ATENDIÓ: {atendio}")
print("="*35)
print(f"{producto:<20} ${precio:>10.2f}")
print("-"*35)
print(f"{'TOTAL:':<20} ${precio:>10.2f}")
print(f"{'EFECTIVO:':<20} ${pago_con:>10.2f}")
print(f"{'CAMBIO:':<20} ${vuelto:>10.2f}")
print("="*35)
print(f"{'¡GRACIAS POR SU COMPRA!':^35}")