from werkzeug.security import generate_password_hash
import sys

if len(sys.argv) != 2:
    print("Informe uma senha nos argumentos.")
    sys.exit(1)

senha = sys.argv[1]
print(generate_password_hash(senha))