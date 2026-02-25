import  json
import pathlib as path

def organizar(config):
    workspace = path.Path(config['path'])
    sep = config['sep']
    sep_nomes = list(sep.keys())
    arquivos = []
    pastas = []

    #separa em arquivos e pastas
    for c in workspace.rglob('*'):
        if c.is_file():
            arquivos.append(c)
        else:
            if c.name not in sep_nomes:
                pastas.append(c)


    #cria as categorias
    for pasta in sep_nomes:
        path.Path(workspace / pasta).mkdir(exist_ok=True)


    #organiza os arquivos
    for arquivo in arquivos:
        movido = False
        for pasta, extencoes in sep.items():
            if arquivo.suffix in extencoes:
                destino = workspace / path.Path(pasta) / arquivo.name
                contador = 1
                while destino.exists():
                    destino = destino.with_stem(f"{arquivo.stem}_{contador}")
                    contador += 1
                arquivo.rename(destino)
                movido = True
                break
        if not movido:
            destino = workspace / "Outros" / arquivo.name
            contador = 1
            while destino.exists():
                destino = destino.with_stem(f"{arquivo.stem}_{contador}")
                contador += 1
            arquivo.rename(destino)

    pastas = sorted(
        pastas,
        key=lambda p: len(p.parts),
        reverse=True
    )
    for pasta in pastas:
        try:
            pasta.rmdir()
        except OSError:
            pass