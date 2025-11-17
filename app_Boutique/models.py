from django.db import models

# =============================
# CATEGORÍA
# =============================
class Categoria(models.Model):
    nombre = models.CharField(max_length=45)
    descripcion = models.TextField()
    fechacreacion = models.DateField(auto_now_add=True)
    activo = models.BooleanField(default=True)
    tipo = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


# =============================
# PRODUCTO
# =============================
class Producto(models.Model):
    nombre = models.CharField(max_length=45)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    marca = models.CharField(max_length=20)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    proveedor = models.ForeignKey('Proveedor', on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nombre


# =============================
# PROVEEDOR
# =============================
class Proveedor(models.Model):
    nombre = models.CharField(max_length=45)
    contacto = models.CharField(max_length=45)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=100)
    rfc = models.CharField(max_length=13)

    def __str__(self):
        return self.nombre


# =============================
# CLIENTE
# =============================
class Cliente(models.Model):
    nombre = models.CharField(max_length=45)
    apellido = models.CharField(max_length=45)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=100)
    genero = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# =============================
# EMPLEADO
# =============================
class Empleado(models.Model):
    nombre = models.CharField(max_length=45)
    puesto = models.CharField(max_length=45)
    departamento = models.CharField(max_length=45)
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


# =============================
# VENTA
# =============================
class Venta(models.Model):
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    fecha = models.DateField()

    def __str__(self):
        return f"Venta {self.id}"
