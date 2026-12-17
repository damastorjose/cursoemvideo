##dissecando uma variável

dig = input('diga algo: ')
tipo = (type(dig))
print('{}, {}, {}, {}, {}, {}, {}.'.format(tipo, dig.isnumeric(),dig.isalnum(),dig.isalpha(),
                                           dig.isspace(),dig.isidentifier(), dig.isprintable()))

