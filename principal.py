from lexico import identificar_tokens
from parser import Parser

codigo_fuente = """
void main() {
    int x = 0;
    for (int i = 0; i < 5; i = i + 1) {
        print(i);
    }
    if (x == 0) {
        println(100);
    } else {
        print(200);
    }
    while (x < 3) {
        x = x + 1;
    }
}
"""

tokens = identificar_tokens(codigo_fuente)
parser = Parser(tokens)
arbol = parser.parsear()

print("Traducción a Python:")
print(arbol.traducirPy())

print("Traducción a Ruby")
print(arbol.traducirRuby())