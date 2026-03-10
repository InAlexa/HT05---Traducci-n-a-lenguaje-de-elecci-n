class NodoAST:
    def traducirPy(self, niv=0): raise NotImplementedError()
    def traducirRuby(self, niv=0): raise NotImplementedError()

class NodoFuncion(NodoAST):
    def __init__(self, tipo, nombre, parametros, cuerpo):
        self.tipo = tipo
        self.nombre = nombre
        self.parametros = parametros
        self.cuerpo = cuerpo

    def traducirPy(self, niv=0):
        ind = "    " * niv
        res = f"{ind}def {self.nombre[1]}():\n"
        for inst in self.cuerpo:
            res += inst.traducirPy(niv + 1)
        return res

    def traducirRuby(self, niv=0):
        ind = "    " * niv
        res = f"{ind}def {self.nombre[1]}\n"
        for inst in self.cuerpo:
            res += inst.traducirRuby(niv + 1)
        res += f"{ind}end\n"
        return res

class NodoIf(NodoAST):
    def __init__(self, condicion, cuerpo_if, cuerpo_else=None):
        self.condicion = condicion
        self.cuerpo_if = cuerpo_if
        self.cuerpo_else = cuerpo_else

    def traducirPy(self, niv=0):
        ind = "    " * niv
        res = f"{ind}if {self.condicion.traducirPy()}:\n"
        for inst in self.cuerpo_if:
            res += inst.traducirPy(niv + 1)
        if self.cuerpo_else:
            res += f"{ind}else:\n"
            for inst in self.cuerpo_else:
                res += inst.traducirPy(niv + 1)
        return res

    def traducirRuby(self, niv=0):
        ind = "    " * niv
        res = f"{ind}if {self.condicion.traducirRuby()}\n"
        for inst in self.cuerpo_if:
            res += inst.traducirRuby(niv + 1)
        if self.cuerpo_else:
            res += f"{ind}else\n"
            for inst in self.cuerpo_else:
                res += inst.traducirRuby(niv + 1)
        res += f"{ind}end\n"
        return res

class NodoWhile(NodoAST):
    def __init__(self, condicion, cuerpo):
        self.condicion = condicion
        self.cuerpo = cuerpo

    def traducirPy(self, niv=0):
        ind = "    " * niv
        res = f"{ind}while {self.condicion.traducirPy()}:\n"
        for inst in self.cuerpo:
            res += inst.traducirPy(niv + 1)
        return res

    def traducirRuby(self, niv=0):
        ind = "    " * niv
        res = f"{ind}while {self.condicion.traducirRuby()}\n"
        for inst in self.cuerpo:
            res += inst.traducirRuby(niv + 1)
        res += f"{ind}end\n"
        return res

class NodoFor(NodoAST):
    def __init__(self, ini, cond, inc, cuerpo):
        self.ini = ini
        self.cond = cond
        self.inc = inc
        self.cuerpo = cuerpo

    def traducirPy(self, niv=0):
        ind = "    " * niv
        res = self.ini.traducirPy(niv)
        res += f"{ind}while {self.cond.traducirPy()}:\n"
        for inst in self.cuerpo:
            res += inst.traducirPy(niv + 1)
        res += self.inc.traducirPy(niv + 1)
        return res

    def traducirRuby(self, niv=0):
        ind = "    " * niv
        res = self.ini.traducirRuby(niv)
        res += f"{ind}while {self.cond.traducirRuby()}\n"
        for inst in self.cuerpo:
            res += inst.traducirRuby(niv + 1)
        res += self.inc.traducirRuby(niv + 1)
        res += f"{ind}end\n"
        return res

class NodoPrint(NodoAST):
    def __init__(self, contenido, nueva_linea):
        self.contenido = contenido
        self.nueva_linea = nueva_linea

    def traducirPy(self, niv=0):
        ind = "    " * niv
        end = "" if self.nueva_linea else ", end=''"
        return f"{ind}print({self.contenido.traducirPy()}{end})\n"

    def traducirRuby(self, niv=0):
        ind = "    " * niv
        cmd = "puts" if self.nueva_linea else "print"
        return f"{ind}{cmd} {self.contenido.traducirRuby()}\n"

class NodoAsignacion(NodoAST):
    def __init__(self, tipo, nombre, expresion):
        self.tipo = tipo
        self.nombre = nombre
        self.expresion = expresion

    def traducirPy(self, niv=0):
        ind = "    " * niv
        return f"{ind}{self.nombre[1]} = {self.expresion.traducirPy()}\n"

    def traducirRuby(self, niv=0):
        ind = "    " * niv
        return f"{ind}{self.nombre[1]} = {self.expresion.traducirRuby()}\n"

class NodoOperacion(NodoAST):
    def __init__(self, izq, op, der):
        self.izq = izq
        self.op = op
        self.der = der

    def traducirPy(self, niv=0):
        return f"({self.izq.traducirPy()} {self.op[1]} {self.der.traducirPy()})"

    def traducirRuby(self, niv=0):
        return f"({self.izq.traducirRuby()} {self.op[1]} {self.der.traducirRuby()})"

class NodoIdentificador(NodoAST):
    def __init__(self, nombre):
        self.nombre = nombre
    def traducirPy(self, niv=0): return self.nombre[1]
    def traducirRuby(self, niv=0): return self.nombre[1]

class NodoNumero(NodoAST):
    def __init__(self, valor):
        self.valor = valor
    def traducirPy(self, niv=0): return self.valor[1]
    def traducirRuby(self, niv=0): return self.valor[1]