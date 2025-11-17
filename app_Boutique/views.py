from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria , Producto , Proveedor, Cliente, Empleado, Venta

def inicio_boutique(request):
    total_categorias = Categoria.objects.count()
    total_productos = Producto.objects.count()
    total_proveedores = Proveedor.objects.count()
    total_clientes = Cliente.objects.count()
    total_empleados = Empleado.objects.count()
    total_ventas = Venta.objects.count()

    categorias = Categoria.objects.all().order_by('nombre')[:5]
    productos = Producto.objects.all().order_by('nombre')[:4]
    proveedores = Proveedor.objects.all().order_by('nombre')[:4]
    clientes = Cliente.objects.all().order_by('nombre')[:4]
    empleados = Empleado.objects.all().order_by('nombre')[:4]
    ventas = Venta.objects.all().order_by('fecha')[:4]

    return render(request, 'inicio.html', {
        'total_categorias': total_categorias,
        'total_productos': total_productos,
        'total_proveedores': total_proveedores,
        'total_clientes': total_clientes,
        'total_empleados': total_empleados,
        'total_ventas': total_ventas,
        'categorias': categorias,
        'productos': productos,
        'proveedores': proveedores,
        'clientes': clientes,
        'empleados': empleados,
        'ventas': ventas,
    })

# Agregar categoría
def agregar_categoria(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        tipo = request.POST.get('tipo')
        activo = True if request.POST.get('activo') == 'on' else False

        Categoria.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            tipo=tipo,
            activo=activo
        )
        return redirect('ver_categorias')
    return render(request, 'categoria/agregar_categoria.html')

# Ver todas
def ver_categorias(request):
    categorias = Categoria.objects.all().order_by('nombre')
    return render(request, 'categoria/ver_categorias.html', {'categorias': categorias})

# Actualizar
def actualizar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    return render(request, 'categoria/actualizar_categoria.html', {'categoria': categoria})

def realizar_actualizacion_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        categoria.nombre = request.POST.get('nombre')
        categoria.descripcion = request.POST.get('descripcion')
        categoria.tipo = request.POST.get('tipo')
        categoria.activo = True if request.POST.get('activo') == 'on' else False
        categoria.save()
        return redirect('ver_categorias')
    return redirect('ver_categorias')

# Borrar
def borrar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('ver_categorias')
    return render(request, 'categoria/borrar_categoria.html', {'categoria': categoria})


# AGREGAR PRODUCTO
def agregar_producto(request):
    categorias = Categoria.objects.all()
    proveedores = Proveedor.objects.all()

    if request.method == 'POST':
        nombre = request.POST['nombre']
        descripcion = request.POST['descripcion']
        precio = request.POST['precio']
        stock = request.POST['stock']
        marca = request.POST['marca']

        categoria_id = request.POST['categoria']  # CORRECTO
        proveedor_id = request.POST['proveedor']  # CORRECTO

        Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            precio=precio,
            stock=stock,
            marca=marca,
            categoria_id=categoria_id,   # CORRECTO
            proveedor_id=proveedor_id    # CORRECTO
        )

        return redirect('/producto/ver/')

    return render(request, 'producto/agregar_producto.html', {
        'categorias': categorias,
        'proveedores': proveedores
    })



def actualizar_producto(request, idproducto):
    producto = Producto.objects.get(id=idproducto)
    categorias = Categoria.objects.all()
    proveedores = Proveedor.objects.all()
    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        producto.descripcion = request.POST['descripcion']
        producto.precio = request.POST['precio']
        producto.stock = request.POST['stock']
        producto.marca = request.POST['marca']
        producto.idcategoria_id = request.POST['categoria']
        producto.idproveedor_id = request.POST['proveedor']
        producto.save()
        return redirect('/producto/ver/')
    return render(request, 'producto/actualizar_producto.html', {'producto': producto, 'categorias': categorias, 'proveedores': proveedores})


# VER PRODUCTOS
def ver_productos(request):
    productos = Producto.objects.all().order_by('nombre')
    return render(request, 'producto/ver_productos.html', {'productos': productos})



# BORRAR PRODUCTO
def borrar_producto(request, idproducto):
    producto = get_object_or_404(Producto, id=idproducto)
    if request.method == 'POST':
        producto.delete()
        return redirect('ver_productos')
    return render(request, 'producto/borrar_producto.html', {'producto': producto})


def ver_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'proveedor/ver_proveedores.html', {'proveedores': proveedores})

def agregar_proveedor(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        contacto = request.POST['contacto']
        telefono = request.POST['telefono']
        direccion = request.POST['direccion']
        rfc = request.POST['rfc']
        Proveedor.objects.create(
            nombre=nombre,
            contacto=contacto,
            telefono=telefono,
            direccion=direccion,
            rfc=rfc
        )
        return redirect('/proveedor/ver/')
    return render(request, 'proveedor/agregar_proveedor.html')

def actualizar_proveedor(request, idproveedor):
    proveedor = get_object_or_404(Proveedor, id=idproveedor)
    if request.method == 'POST':
        proveedor.nombre = request.POST['nombre']
        proveedor.contacto = request.POST['contacto']
        proveedor.telefono = request.POST['telefono']
        proveedor.direccion = request.POST['direccion']
        proveedor.rfc = request.POST['rfc']
        proveedor.save()
        return redirect('/proveedor/ver/')
    return render(request, 'proveedor/actualizar_proveedor.html', {'proveedor': proveedor})

def borrar_proveedor(request, idproveedor):
    proveedor = Proveedor.objects.get(id=idproveedor)

    if request.method == "POST":
        proveedor.delete()
        return redirect('ver_proveedores')

    return render(request, "proveedor/borrar_proveedor.html", {"proveedor": proveedor})


# =============================
# CLIENTES
# =============================
def ver_clientes(request):
    clientes = Cliente.objects.all().order_by('nombre')
    return render(request, 'cliente/ver_clientes.html', {'clientes': clientes})

def agregar_cliente(request):
    if request.method == 'POST':
        Cliente.objects.create(
            nombre=request.POST.get('nombre'),
            apellido=request.POST.get('apellido'),
            telefono=request.POST.get('telefono'),
            direccion=request.POST.get('direccion'),
            genero=request.POST.get('genero'),
        )
        return redirect('ver_clientes')
    return render(request, 'cliente/agregar_cliente.html')

def actualizar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre')
        cliente.apellido = request.POST.get('apellido')
        cliente.telefono = request.POST.get('telefono')
        cliente.direccion = request.POST.get('direccion')
        cliente.genero = request.POST.get('genero')
        cliente.save()
        return redirect('ver_clientes')
    return render(request, 'cliente/actualizar_cliente.html', {'cliente': cliente})

def borrar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('ver_clientes')
    return render(request, 'cliente/borrar_cliente.html', {'cliente': cliente})


# =============================
# EMPLEADOS
# =============================
def ver_empleados(request):
    empleados = Empleado.objects.all().order_by('nombre')
    return render(request, 'empleado/ver_empleados.html', {'empleados': empleados})

def agregar_empleado(request):
    if request.method == 'POST':
        Empleado.objects.create(
            nombre=request.POST.get('nombre'),
            puesto=request.POST.get('puesto'),
            departamento=request.POST.get('departamento'),
            salario=request.POST.get('salario'),
            telefono=request.POST.get('telefono'),
        )
        return redirect('ver_empleados')
    return render(request, 'empleado/agregar_empleado.html')

def actualizar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    if request.method == 'POST':
        empleado.nombre = request.POST.get('nombre')
        empleado.puesto = request.POST.get('puesto')
        empleado.departamento = request.POST.get('departamento')
        empleado.salario = request.POST.get('salario')
        empleado.telefono = request.POST.get('telefono')
        empleado.save()
        return redirect('ver_empleados')
    return render(request, 'empleado/actualizar_empleado.html', {'empleado': empleado})

def borrar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    if request.method == 'POST':
        empleado.delete()
        return redirect('ver_empleados')
    return render(request, 'empleado/borrar_empleado.html', {'empleado': empleado})


# =============================
# VENTAS
# =============================
def ver_ventas(request):
    ventas = Venta.objects.all()
    return render(request, 'venta/ver_ventas.html', {'ventas': ventas})

def agregar_venta(request):
    empleados = Empleado.objects.all()
    clientes = Cliente.objects.all()
    productos = Producto.objects.all()

    if request.method == 'POST':
        empleado_id = request.POST.get('empleado')
        cliente_id = request.POST.get('cliente')
        producto_id = request.POST.get('producto')
        fecha = request.POST.get('fecha')

        empleado = get_object_or_404(Empleado, id=empleado_id)
        cliente = get_object_or_404(Cliente, id=cliente_id)
        producto = get_object_or_404(Producto, id=producto_id)

        Venta.objects.create(
            empleado=empleado,
            cliente=cliente,
            producto=producto,
            fecha=fecha
        )
        return redirect('ver_ventas')

    return render(request, 'venta/agregar_venta.html', {
        'empleados': empleados,
        'clientes': clientes,
        'productos': productos
    })

def borrar_venta(request, id):
    venta = get_object_or_404(Venta, id=id)
    if request.method == 'POST':
        venta.delete()
        return redirect('ver_ventas')
    return render(request, 'venta/borrar_venta.html', {'venta': venta})
