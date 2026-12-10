# Command Helper 

Este projeto é um helper de comandos a explicar e ajudar na aplicação e utilização de comandos em varios ambientes



# Ambientes Permitidos pelo projeto
    Sistemas
| Windows |
| :--- |
- Windows 10
- Windows 11
- Windows ssh (tool)

| Linux |
| :--- |
- Fedora
- Debian
- Arch
- FreeBSD

| MacOS |
| :--- |
- Não Suportado


#
    Ferramentas



# Como instalar e Usar
| Dependencias |
| :--- |
- Python 3.7+


| Instalação |
| :--- |

- Instalar o repositorio

```bash
# Linux / MacOS / Termux
git clone https://github.com/VascoED/CommandHelperPiTao.git
cd CommandHelperPiTao

# Windows (10/11)
git clone https://github.com/VascoED/CommandHelperPiTao.git
cd CommandHelperPiTao
```

- Montar a aplicação

```bash
# Linux / MacOS / Termux
python3 -m venv .venv
pip3 install -r requirements.txt --breaksystem-packages

# Windows (10/11)
python -m venv .venv
python -m pip install requirements.txt
```

- Execução do aplicativo
```bash
```

- Montar Binários (pyinstaller)
```bash
# Linux / MacOS
pyinstaller --onefile --optimize 2 --icon

# Windows (10/11)

```

- Montar Binários (nuitka)
```bash
# Linux / MacOS
python3 -m nuitka .\CommandHelper.py --name "chelper"

# Windows (10/11)
python -m nuitka .\CommandHelper.py --name "chelper"
```
