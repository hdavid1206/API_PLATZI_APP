import requests

base_url = "https://api.escuelajs.co/api/v1/"

def mostrar_menu():
    print("\n" + "=" * 60)
    print("🛍️  PLATZI FAKE STORE API - OPERACIONES CRUD")
    print("=" * 60)
    print("📋 Selecciona la operación que deseas realizar:")
    print("─" * 40)
    print("1️⃣  GET - Consultar Productos")
    print("2️⃣  POST - Crear Producto")
    print("3️⃣  PUT - Actualizar Producto")
    print("4️⃣  DELETE - Eliminar Producto")
    print("5️⃣  GET - Consultar Categorías")
    print("6️⃣  GET - Buscar Producto por ID")
    print("0️⃣  Salir")
    print("─" * 40)

def get_productos():
    print("\n📋 GET PRODUCTS")
    print("🔍 Consultando productos...")
    
    try:
        response_get = requests.get(f"{base_url}products/")
        datos = response_get.json()
        
        print(f"✅ Código de Estado: {response_get.status_code}")
        print(f"📊 Total de productos encontrados: {len(datos)}")
        
        print("\n🔍 Primeros 5 productos:")
        for i, producto in enumerate(datos[:5]):
            print(f"   {i+1}. 📦 {producto.get('title', 'Sin título')}")
            print(f"      💰 Precio: ${producto.get('price', 0)}")
            print(f"      🆔 ID: {producto.get('id', 'N/A')}")
            print("      " + "─" * 30)
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al consultar productos: {e}")

def post_producto():
    print("\n➕ POST - Crear Producto")
    print("📝 Ingresa los datos del nuevo producto:")
    
    try:
        titulo = input("📦 Título del producto: ").strip()
        if not titulo:
            titulo = "Producto sin título"
            
        try:
            precio = float(input("💰 Precio ($): "))
        except ValueError:
            precio = 0
            print("⚠️ Precio inválido, se asignará $0")
            
        descripcion = input("📝 Descripción: ").strip()
        if not descripcion:
            descripcion = "Sin descripción"
            
        try:
            categoria_id = int(input("🏷️ ID de categoría (número): "))
        except ValueError:
            categoria_id = 1
            print("⚠️ ID inválido, se asignará categoría 1")
            
        imagen_url = input("🖼️ URL de imagen (opcional): ").strip()
        if not imagen_url:
            imagen_url = "https://placeimg.com/640/480/any"
        
        new_product = {
            "title": titulo,
            "price": precio,
            "description": descripcion,
            "categoryId": categoria_id,
            "images": [imagen_url]
        }
        
        response_post = requests.post(f"{base_url}products/", json=new_product)
        datos_post = response_post.json()
        
        print(f"\n✅ Código de Estado: {response_post.status_code}")
        print("🎉 Producto Creado:")
        print(f"   🆔 ID: {datos_post.get('id', 'N/A')}")
        print(f"   📦 Título: {datos_post.get('title', 'N/A')}")
        print(f"   💰 Precio: ${datos_post.get('price', 'N/A')}")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al crear producto: {e}")

def put_producto():
    print("\n🔄 PUT - Actualizar Producto")
    
    try:
        product_id = input("🆔 Ingresa el ID del producto a actualizar: ").strip()
        if not product_id:
            print("❌ ID requerido")
            return
            
        print(f"📝 Ingresa los nuevos datos para el producto ID: {product_id}")
        
        titulo = input("📦 Nuevo título: ").strip()
        if not titulo:
            titulo = "Título actualizado"
            
        try:
            precio = float(input("💰 Nuevo precio ($): "))
        except ValueError:
            precio = 0
            
        descripcion = input("📝 Nueva descripción: ").strip()
        if not descripcion:
            descripcion = "Descripción actualizada"
            
        imagen_url = input("🖼️ Nueva URL de imagen (opcional): ").strip()
        if not imagen_url:
            imagen_url = "https://placeimg.com/640/480/any"
        
        product_updated = {
            "title": titulo,
            "price": precio,
            "description": descripcion,
            "images": [imagen_url]
        }
        
        response_put = requests.put(f"{base_url}products/{product_id}", json=product_updated)
        datos_put = response_put.json()
        
        print(f"\n✅ Código de Estado: {response_put.status_code}")
        print("🔄 Producto Actualizado:")
        print(f"   📦 Título: {datos_put.get('title', 'N/A')}")
        print(f"   💰 Precio: ${datos_put.get('price', 'N/A')}")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al actualizar producto: {e}")

def delete_producto():
    print("\n🗑️ DELETE - Eliminar Producto")
    
    try:
        product_id = input("🆔 Ingresa el ID del producto a eliminar: ").strip()
        if not product_id:
            print("❌ ID requerido")
            return
            
        confirmacion = input(f"⚠️ ¿Estás seguro de eliminar el producto ID {product_id}? (s/N): ").lower()
        
        if confirmacion == 's':
            response_delete = requests.delete(f"{base_url}products/{product_id}")
            
            print(f"\n✅ Código de Estado: {response_delete.status_code}")
            
            if response_delete.status_code == 200:
                print("🗑️ Producto eliminado exitosamente")
                try:
                    respuesta = response_delete.json()
                    print(f"📋 Respuesta JSON: {respuesta}")
                except:
                    print("📋 Producto eliminado correctamente")
            else:
                print("❌ Error al eliminar el producto")
        else:
            print("❌ Eliminación cancelada")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al eliminar producto: {e}")

def get_categorias():
    print("\n📂 GET - Consultar Categorías")
    print("🔍 Consultando categorías...")
    
    try:
        response_categories = requests.get(f"{base_url}categories/")
        categorias = response_categories.json()
        
        print(f"✅ Código de Estado: {response_categories.status_code}")
        print(f"📊 Total de categorías encontradas: {len(categorias)}")
        
        print("\n🏷️ Categorías disponibles:")
        for categoria in categorias:
            print(f"   • {categoria.get('name', 'Sin nombre')} (ID: {categoria.get('id', 'N/A')})")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al consultar categorías: {e}")

def get_producto_por_id():
    print("\n🔍 GET - Buscar Producto por ID")
    
    try:
        product_id = input("🆔 Ingresa el ID del producto a buscar: ").strip()
        if not product_id:
            print("❌ ID requerido")
            return
            
        print(f"🔍 Buscando producto ID: {product_id}...")
        
        response_single = requests.get(f"{base_url}products/{product_id}")
        
        print(f"✅ Código de Estado: {response_single.status_code}")
        
        if response_single.status_code == 200:
            producto_individual = response_single.json()
            
            print("🎯 Producto encontrado:")
            print("═" * 40)
            print(f"📦 Título: {producto_individual.get('title', 'N/A')}")
            print(f"💰 Precio: ${producto_individual.get('price', 'N/A')}")
            print(f"📝 Descripción: {producto_individual.get('description', 'Sin descripción')}")
            
            categoria = producto_individual.get('category', {})
            if categoria:
                print(f"🏷️ Categoría: {categoria.get('name', 'N/A')}")
            
            print("═" * 40)
        else:
            print("❌ Producto no encontrado")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al buscar producto: {e}")

def main():
    print("🛍️ Bienvenido a Platzi Fake Store API")
    
    while True:
        try:
            mostrar_menu()
            opcion = input("\n👉 Selecciona una opción (0-6): ").strip()
            
            if opcion == "1":
                get_productos()
                
            elif opcion == "2":
                post_producto()
                
            elif opcion == "3":
                put_producto()
                
            elif opcion == "4":
                delete_producto()
                
            elif opcion == "5":
                get_categorias()
                
            elif opcion == "6":
                get_producto_por_id()
                
            elif opcion == "0":
                print("\n👋 ¡Gracias por usar Platzi Store API!")
                break
                
            else:
                print("❌ Opción no válida. Selecciona un número del 0 al 6.")
                
            input("\n⏸️ Presiona Enter para continuar...")
            
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta la vista!")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()
    