from config import supabase

class TransaccionesDAO:
    @staticmethod
    def insertar_gasto(id_persona: int, monto: float, concepto: str):
        """Inserta un nuevo gasto en la base de datos."""
        # Se lanza una excepción si falla, el controlador superior la atrapará
        response = supabase.table("transacciones").insert({
            "id_persona": id_persona, 
            "monto": monto, 
            "concepto": concepto, 
            "tipo": "Gasto Extra"
        }).execute()
        return response

    @staticmethod
    def obtener_deudas(id_persona: int):
        """Obtiene el reporte de deudas (Ejemplo para el futuro)."""
        # Aquí iría la consulta a Supabase
        pass