INSTRUCCIONES DE ACCESO – BACKEND

Servidor:
http://localhost:3000

CREDENCIALES DE PRUEBA

Usuario: admin
Contraseña: 1234

LOGIN

Método: POST
Ruta: http://localhost:3000/login

Después de realizar el login correctamente, el sistema genera un token JWT.

RUTA PROTEGIDA

Método: GET
Ruta: http://localhost:3000/residentes

La ruta requiere el token JWT generado después del login.

Sin token:
"Token requerido"

Con token:
Se permite el acceso a la lista de residentes.
