#generátor jako getline (číst do určitého symbolu), with open...
from pathlib import Path

def generator(file):

    while True:
        line = file.readline().strip()
        if not line:
            break
        yield line


def read_until(file, znak = "\n"):
    with open(file,'r',encoding='utf-8') as f:

        block = []
        for line in f:
            for char in line:
                if char != znak:
                    block.append(char)
                else:
                    yield "".join(block)
                    block.clear()
        if block:  # Vypustí zbytek textu, pokud soubor nekončí hledaným znakem
            yield "".join(block)
            


if __name__ == ("__main__"):
    path = Path(__file__).parent / "data.txt"
    

    gen = generator(path)
    gen = read_until(path)
    while True:
        try:
            radek = next(gen)
            print(radek)
        except StopIteration:
            print("konec souboru")
            break
    

    """
    for block in read_until(path,";"):
        print(block.strip())"""