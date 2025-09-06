#@ -1,88 +0,0 @@
import xml.etree.ElementTree as et
import os
from datetime import datetime

path = os.path.join(
    "C:\\Users", "USER", "OneDrive", "Desktop", "Github", "Xml-Sweeper", "xmls"
)

arquivos = os.listdir(path)
for arquivo in arquivos:
    if arquivo.lower().endswith(".xml"):
        caminho_completo = os.path.join(path, arquivo)
        tree = et.parse(caminho_completo)
        root = tree.getroot()
        print(f"Lido: {arquivo}, root tag: {root.tag}")

        ns = {"ns": "http://www.portalfiscal.inf.br/nfe"}

        # Númerto da nota fiscal
        nNF_tag = root.find(".//ns:ide/ns:nNF", ns)
        if nNF_tag is not None:
            num_nf = nNF_tag.text
            print(f"Número da nota fiscal: {num_nf}")
        else:
            print(f"Número da nota fiscal não encontrado no arquivo {arquivo}")

        # Série
        serie_tag = root.find(".//ns:ide/ns:serie", ns)
        if serie_tag is not None:
            serie = serie_tag.text
            print(f"Série da nota fiscal: {serie}")
        else:
            print(f"Série não encontrada no arquivo {arquivo}")

        # Data de emissão
        dhEmi_tag = root.find(".//ns:ide/ns:dhEmi", ns)
        if dhEmi_tag is not None:
            data_emissao_str = dhEmi_tag.text
            data_emissao_dt = datetime.fromisoformat(data_emissao_str)
            data_emissao = data_emissao_dt.date()
            print(f"Data de emissão: {data_emissao}")
        else:
            print(f"Data de emissão não encontrada no arquivo {arquivo}")

        # Destinatário
        xNome_tag = root.find(".//ns:dest/ns:xNome", ns)
        if xNome_tag is not None:
            destinatario = xNome_tag.text
            print(f"Destinatário: {destinatario}")
        else:
            print(f"Destinatário não encontrado no arquivo {arquivo}")

        produtos ={}
        contador_produto = 0
        for det in root.findall(".//ns:det", ns):
            contador_produto += 1

            # inicializa o dicionário do produto
            produtos[f"produto{contador_produto}"] = {}

            # Descrição
            prod_tag = det.find("ns:prod/ns:xProd", ns)
            if prod_tag is not None:
                produtos[f"produto{contador_produto}"]["Descrição"] = prod_tag.text
                print(f"Produto {contador_produto}: Descrição: {prod_tag.text}")

            else:
                print(f"Produto não encontrado no arquivo {arquivo}")

            # CFOP
            CFOP_tag = det.find("ns:prod/ns:CFOP", ns)
            if CFOP_tag is not None:
                produtos[f"produto{contador_produto}"]["CFOP"] = CFOP_tag.text
                print(f"Produto {contador_produto}: CFOP: {CFOP_tag.text}")

            else:
                produtos[f"produto{contador_produto}"]["CFOP"] = None

            # Quantidade
            qCom_tag = det.find("ns:prod/ns:qCom", ns)
            if qCom_tag is not None:
                quantidade = float(qCom_tag.text)
                produtos[f"produto{contador_produto}"]["Quantidade"] = quantidade
                print(f"Produto {contador_produto}: Quantidade: {quantidade:.2f}")

            else:
                produtos[f"produto{contador_produto}"]["Quantidade"] = None

            # Valor Unitário
            vUnCom_tag = det.find("ns:prod/ns:vUnCom", ns)
            if vUnCom_tag is not None:
                valor_unitario = float(vUnCom_tag.text)
                produtos[f"produto{contador_produto}"]["Valor Unitário"] = valor_unitario
                print(f"Produto {contador_produto}: Valor Unitário: {valor_unitario:.2f}")

            else:
                produtos[f"produto{contador_produto}"]["Valor Unitário"] = None
            print("")

    print("_" * 30)