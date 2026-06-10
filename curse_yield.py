print(__name__)


def gen1():#você pode começar uma sequencia em um generator
    yield 1
    yield 2
    yield 3


def gen2():
    yield from gen1()#e pode continuar essa sequência em outro generator
    yield 4
    yield 5
    yield 6

def gen3():
    yield from gen1()
    yield 40
    yield 50
    yield 60

g2=gen2()
g3=gen3()

for number in g2:
    print(number)


for number in g3:
    print(number)