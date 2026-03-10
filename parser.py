from lista_cosas import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def actual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consumir(self, tipo=None, valor=None):
        tok = self.actual()
        if tok and (tipo is None or tok[0] == tipo) and (valor is None or tok[1] == valor):
            self.pos += 1
            return tok
        raise SyntaxError(f"Error: se esperaba {tipo} {valor}, se obtuvo {tok}")

    def parsear(self):
        return self.funcion()

    def funcion(self):
        tipo = self.consumir('KEYWORD')
        nom = self.consumir('IDENTIFIER')
        self.consumir('DELIMITER', '(')
        self.consumir('DELIMITER', ')')
        self.consumir('DELIMITER', '{')
        cuerpo = self.cuerpo()
        self.consumir('DELIMITER', '}')
        return NodoFuncion(tipo, nom, [], cuerpo)

    def cuerpo(self):
        insts = []
        while self.actual() and self.actual()[1] != '}':
            val = self.actual()[1]
            if val == 'for': insts.append(self.parsear_for())
            elif val == 'if': insts.append(self.parsear_if())
            elif val == 'while': insts.append(self.parsear_while())
            elif val in ['print', 'println']: insts.append(self.parsear_print())
            elif val in ['int', 'float']: insts.append(self.parsear_declaracion())
            else: insts.append(self.parsear_asignacion_simple())
        return insts

    def parsear_for(self):
        self.consumir('KEYWORD', 'for')
        self.consumir('DELIMITER', '(')
        ini = self.parsear_declaracion()
        cond = self.expresion()
        self.consumir('DELIMITER', ';')
        inc = self.parsear_inc_for()
        self.consumir('DELIMITER', ')')
        self.consumir('DELIMITER', '{')
        cuerpo = self.cuerpo()
        self.consumir('DELIMITER', '}')
        return NodoFor(ini, cond, inc, cuerpo)

    def parsear_if(self):
        self.consumir('KEYWORD', 'if')
        self.consumir('DELIMITER', '(')
        cond = self.expresion()
        self.consumir('DELIMITER', ')')
        self.consumir('DELIMITER', '{')
        c_if = self.cuerpo()
        self.consumir('DELIMITER', '}')
        c_else = None
        if self.actual() and self.actual()[1] == 'else':
            self.consumir('KEYWORD', 'else')
            self.consumir('DELIMITER', '{')
            c_else = self.cuerpo()
            self.consumir('DELIMITER', '}')
        return NodoIf(cond, c_if, c_else)

    def parsear_while(self):
        self.consumir('KEYWORD', 'while')
        self.consumir('DELIMITER', '(')
        cond = self.expresion()
        self.consumir('DELIMITER', ')')
        self.consumir('DELIMITER', '{')
        cuerpo = self.cuerpo()
        self.consumir('DELIMITER', '}')
        return NodoWhile(cond, cuerpo)

    def parsear_print(self):
        tok = self.consumir('KEYWORD')
        self.consumir('DELIMITER', '(')
        cont = self.expresion()
        self.consumir('DELIMITER', ')')
        self.consumir('DELIMITER', ';')
        return NodoPrint(cont, tok[1] == 'println')

    def parsear_declaracion(self):
        tipo = self.consumir('KEYWORD')
        nom = self.consumir('IDENTIFIER')
        self.consumir('OPERATOR', '=')
        exp = self.expresion()
        self.consumir('DELIMITER', ';')
        return NodoAsignacion(tipo, nom, exp)

    def parsear_asignacion_simple(self):
        nom = self.consumir('IDENTIFIER')
        self.consumir('OPERATOR', '=')
        exp = self.expresion()
        self.consumir('DELIMITER', ';')
        return NodoAsignacion(None, nom, exp)

    def parsear_inc_for(self):
        nom = self.consumir('IDENTIFIER')
        self.consumir('OPERATOR', '=')
        exp = self.expresion()
        return NodoAsignacion(None, nom, exp)

    def expresion(self):
        izq = self.primario()
        while self.actual() and self.actual()[0] == 'OPERATOR':
            op = self.consumir('OPERATOR')
            der = self.primario()
            izq = NodoOperacion(izq, op, der)
        return izq

    def primario(self):
        tok = self.actual()
        if tok[0] == 'NUMBER': return NodoNumero(self.consumir('NUMBER'))
        if tok[0] == 'IDENTIFIER': return NodoIdentificador(self.consumir('IDENTIFIER'))
        raise SyntaxError(f"Token inesperado: {tok}")