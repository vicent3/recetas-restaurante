"""
Script para poblar la base de datos con datos de ejemplo.
Ejecutar: venv/Scripts/python seed_data.py
"""
from app import create_app
from app.extensions import db
from app.models.categoria import Categoria
from app.models.ingrediente import Ingrediente
from app.models.receta import Receta
from app.models.receta_ingrediente import RecetaIngrediente

app = create_app()

with app.app_context():
    # Verificar si ya hay datos
    if Categoria.query.count() > 0:
        print("La base de datos ya tiene datos. No se agregaron duplicados.")
        exit()

    print("Poblando base de datos con datos de ejemplo...")

    # ============ CATEGORÍAS ============
    categorias = [
        Categoria(nombre="Entradas"),
        Categoria(nombre="Platos Principales"),
        Categoria(nombre="Postres"),
        Categoria(nombre="Bebidas"),
        Categoria(nombre="Ensaladas"),
    ]
    db.session.add_all(categorias)
    db.session.flush()

    # ============ INGREDIENTES ============
    ingredientes = [
        Ingrediente(nombre="Papa", unidad_medida="unidad"),
        Ingrediente(nombre="Cebolla", unidad_medida="unidad"),
        Ingrediente(nombre="Ajo", unidad_medida="diente"),
        Ingrediente(nombre="Tomate", unidad_medida="unidad"),
        Ingrediente(nombre="Pollo", unidad_medida="kg"),
        Ingrediente(nombre="Carne de res", unidad_medida="kg"),
        Ingrediente(nombre="Arroz", unidad_medida="taza"),
        Ingrediente(nombre="Fideos", unidad_medida="gramos"),
        Ingrediente(nombre="Huevo", unidad_medida="unidad"),
        Ingrediente(nombre="Leche", unidad_medida="litro"),
        Ingrediente(nombre="Harina", unidad_medida="taza"),
        Ingrediente(nombre="Azúcar", unidad_medida="taza"),
        Ingrediente(nombre="Sal", unidad_medida="cucharadita"),
        Ingrediente(nombre="Pimienta", unidad_medida="cucharadita"),
        Ingrediente(nombre="Aceite", unidad_medida="cucharada"),
        Ingrediente(nombre="Mantequilla", unidad_medida="cucharada"),
        Ingrediente(nombre="Queso", unidad_medida="gramos"),
        Ingrediente(nombre="Lechuga", unidad_medida="unidad"),
        Ingrediente(nombre="Zanahoria", unidad_medida="unidad"),
        Ingrediente(nombre="Limón", unidad_medida="unidad"),
    ]
    db.session.add_all(ingredientes)
    db.session.flush()

    # ============ RECETAS ============
    receta1 = Receta(
        nombre="Ensalada César",
        descripcion="Ensalada clásica con pollo, lechuga y aderezo cremoso",
        instrucciones="1. Lavar y cortar la lechuga. 2. Cocinar el pollo y desmenuzarlo. 3. Mezclar con el aderezo. 4. Servir con crutones y queso rallado.",
        categoria_id=categorias[4].id,  # Ensaladas
    )

    receta2 = Receta(
        nombre="Pollo al horno con papas",
        descripcion="Pollo horneado con papas y especias",
        instrucciones="1. Sazonar el pollo con sal, pimienta y ajo. 2. Pelar y cortar las papas. 3. Colocar todo en una bandeja. 4. Hornear a 180°C por 45 minutos.",
        categoria_id=categorias[1].id,  # Platos Principales
    )

    receta3 = Receta(
        nombre="Flan de caramelo",
        descripcion="Postre tradicional de flan con caramelo líquido",
        instrucciones="1. Hacer el caramelo con azúcar y agua. 2. Mezclar leche, huevos, azúcar y esencia de vainilla. 3. Verter en molde caramelizado. 4. Cocinar al baño maría por 40 minutos.",
        categoria_id=categorias[2].id,  # Postres
    )

    receta4 = Receta(
        nombre="Arroz con pollo",
        descripcion="Arroz cocinado con pollo, verduras y especias",
        instrucciones="1. Dorar el pollo en aceite. 2. Agregar cebolla, ajo y tomate picados. 3. Incorporar el arroz y caldo. 4. Cocinar a fuego lento por 20 minutos.",
        categoria_id=categorias[1].id,  # Platos Principales
    )

    receta5 = Receta(
        nombre="Limonada natural",
        descripcion="Refrescante limonada con hierbabuena",
        instrucciones="1. Exprimir los limones. 2. Mezclar el jugo con agua y azúcar al gusto. 3. Agregar hielo y hojas de hierbabuena. 4. Servir bien frío.",
        categoria_id=categorias[3].id,  # Bebidas
    )

    db.session.add_all([receta1, receta2, receta3, receta4, receta5])
    db.session.flush()

    # ============ RELACIONES RECETA <-> INGREDIENTE ============
    relaciones = [
        # Ensalada César
        RecetaIngrediente(receta_id=receta1.id, ingrediente_id=ingredientes[17].id, cantidad=1),    # Lechuga
        RecetaIngrediente(receta_id=receta1.id, ingrediente_id=ingredientes[4].id, cantidad=0.5),    # Pollo
        RecetaIngrediente(receta_id=receta1.id, ingrediente_id=ingredientes[16].id, cantidad=50),    # Queso
        RecetaIngrediente(receta_id=receta1.id, ingrediente_id=ingredientes[12].id, cantidad=1),     # Sal
        RecetaIngrediente(receta_id=receta1.id, ingrediente_id=ingredientes[13].id, cantidad=1),     # Pimienta
        # Pollo al horno con papas
        RecetaIngrediente(receta_id=receta2.id, ingrediente_id=ingredientes[4].id, cantidad=1),      # Pollo
        RecetaIngrediente(receta_id=receta2.id, ingrediente_id=ingredientes[0].id, cantidad=4),      # Papa
        RecetaIngrediente(receta_id=receta2.id, ingrediente_id=ingredientes[2].id, cantidad=3),      # Ajo
        RecetaIngrediente(receta_id=receta2.id, ingrediente_id=ingredientes[12].id, cantidad=1),     # Sal
        RecetaIngrediente(receta_id=receta2.id, ingrediente_id=ingredientes[13].id, cantidad=1),     # Pimienta
        # Flan de caramelo
        RecetaIngrediente(receta_id=receta3.id, ingrediente_id=ingredientes[9].id, cantidad=1),      # Leche
        RecetaIngrediente(receta_id=receta3.id, ingrediente_id=ingredientes[8].id, cantidad=4),      # Huevo
        RecetaIngrediente(receta_id=receta3.id, ingrediente_id=ingredientes[11].id, cantidad=1),     # Azúcar
        # Arroz con pollo
        RecetaIngrediente(receta_id=receta4.id, ingrediente_id=ingredientes[4].id, cantidad=0.5),    # Pollo
        RecetaIngrediente(receta_id=receta4.id, ingrediente_id=ingredientes[6].id, cantidad=2),      # Arroz
        RecetaIngrediente(receta_id=receta4.id, ingrediente_id=ingredientes[1].id, cantidad=1),      # Cebolla
        RecetaIngrediente(receta_id=receta4.id, ingrediente_id=ingredientes[2].id, cantidad=2),      # Ajo
        RecetaIngrediente(receta_id=receta4.id, ingrediente_id=ingredientes[3].id, cantidad=2),      # Tomate
        # Limonada
        RecetaIngrediente(receta_id=receta5.id, ingrediente_id=ingredientes[19].id, cantidad=4),     # Limón
        RecetaIngrediente(receta_id=receta5.id, ingrediente_id=ingredientes[11].id, cantidad=0.5),   # Azúcar
    ]
    db.session.add_all(relaciones)

    db.session.commit()
    print("✅ Base de datos poblada exitosamente!")
    print(f"   - {len(categorias)} categorías")
    print(f"   - {len(ingredientes)} ingredientes")
    print(f"   - {len([receta1, receta2, receta3, receta4, receta5])} recetas")
    print(f"   - {len(relaciones)} relaciones receta-ingrediente")