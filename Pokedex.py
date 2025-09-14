from mongoengine import (
    Document, EmbeddedDocument,
    StringField, IntField, ListField,FloatField,DateTimeField, EmbeddedDocumentField, connect
)
from datetime import datetime

# conexao
connect(
    db="204128",             
    username="204128",      
    password="204128",      
    host="177.67.253.61",            
    port= 27017,
    authentication_source="204128" 
)

# ----criando as classes--------

class Ataques(EmbeddedDocument):
    nome = StringField(required=True, max_length=100)
    tipo = StringField(required=True, max_length=100)
    poder = IntField(min_value=0)
    efeito =StringField(required=True, max_length=300)

    def __str__(self):
        return (f"Nome do ataque{self.nome} \n"
                f"Tipo: {self.tipo} \n"
                f"Dano: {self.poder} \n"
                f"Efeito: {self.efeito}") 

class Regiao(EmbeddedDocument):
    nome = StringField(required=True, max_length=100)
    clima = StringField(required=True, max_length=100)
    vegetacao = StringField(required=True, max_length=100)
    
    def __str__(self):
        return (f"Nome da regiao{self.nome} \n"
                f"Clima: {self.clima} \n"
                f"Vegatacao: {self.vegetacao} \n") 


class Pokemon(EmbeddedDocument):
    nome = StringField(required=True, max_length=100)
    id = IntField(min_value=1)
    tipo =StringField(required=True, max_length=100)
    ps =IntField(min_value=1)
    peso = FloatField(required=True, min_value=0.1)
    fraquezas =StringField(required=True, max_length=200)
    dataCaptura = DateTimeField(required=True)
    regiao = ListField(EmbeddedDocumentField(Regiao))
    ataques = ListField(EmbeddedDocumentField(Ataques))

    def __str__(self):
        return f"{self.nome} - {self.tipo}"
    

class Pokedex(Document):
    nomePokedex = StringField(required=True, max_length=100)
    nomeProprietario = StringField(required=True, max_length=100)
    pokemons = ListField(EmbeddedDocumentField(Pokemon))

    def __str__(self):
        return f"{self.nomeProprietario}"
    

# ---------CRUDS-------

# CRUD pokedex
def criar_pokedex():
    nomeP = input("Nome da sua pokedex: ")
    nomeC = input("Nome do caçador: ")
    pokedex = Pokedex(nomePokedex = nomeP,nomeProprietario=nomeC, pokemons=[])
    pokedex.save()
    print(f"\n📱 Pokedex do caçador '{nomeC}' criado com sucesso!!")

 
def listar_pokedex():
    print("\n📱 Lista de pokedex:")
    for pokedex in Pokedex.objects:
        print(f"- {pokedex.nomePokedex}")

def atualizar_pokedex():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex para ser atualizada: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrado!")
        return
    novo_nome = input(f"Novo nome para '{pokedex.nomePokedex}': ")
    pokedex.nomePokedex = novo_nome
    pokedex.save()
    print(f"Nome da pokedex atualizada para {novo_nome}!")


def deletar_pokedex():
    listar_pokedex()
    nome_pokedex = input("\nDigite o nome da pokedex para ser deletada: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrado!")
        return
    pokedex.delete()
    print(f"\n❌ Pokedex '{nome_pokedex}' e seus pokemons foram removidos!")


#-----------CRUD pokemon------------

def criar_pokemon():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    
    nome  = input("Nome do pokemon: ")
    id = int(input("Id : "))
    tipo  = input("Qual o tipo: ")
    ps  = int(input("PS: "))
    peso  = float(input("Peso: "))
    fraquezas  = input("Fraquezas: ")
    data  = input("Data de captura (dd/mm/yyyy): ")
    data = datetime.strptime(data, "%d/%m/%Y")

    novo_pokemon = Pokemon(nome=nome, id=id,tipo=tipo,ps=ps,peso=peso,fraquezas=fraquezas,dataCaptura = data, ataques=[],regiao = [])
    pokedex.pokemons.append(novo_pokemon)
    pokedex.save()
    print(f"✅ Pokemon '{nome}' adicionado a pokedex '{pokedex.nomePokedex}'!")

def listar_pokemons():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg, Fraquezas:{pokemon.fraquezas}, Data Captura: {pokemon.dataCaptura}  ")


def atualizar_pokemon():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    

    nome_pokemon = input("Nome do pokemon que deseja atualizar: ")
    pokemon = next((p for p in pokedex.pokemons if p.nome == nome_pokemon), None)
    
    if not pokemon:
        print("⚠️ Pokemon não encontrado!")
        return

    novo_nome = input(f"Novo nome para '{pokemon.nome}' (Enter para manter): ") or pokemon.nome
    novo_tipo = input(f"Alterar Tipo '{pokemon.tipo}' (Enter para manter): ") or pokemon.tipo
    novo_ps = input(f"Alterar PS '{pokemon.ps}' (Enter para manter): ") or pokemon.ps
    novo_peso = input(f"Alterar peso '{pokemon.peso:.2f}' (Enter para manter): ") or pokemon.peso

    pokemon.nome = novo_nome
    pokemon.tipo = novo_tipo
    pokemon.ps = int(novo_ps)
    pokemon.peso = float(novo_peso)

    pokedex.save()
    print(f"\n✅ Pokemon '{pokemon.nome}' atualizado com sucesso!")


def deletar_pokemon():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")

    nome_pokemon = input("Digite o nome da pokemon para deletar: ")
    pokemon = next((p for p in pokedex.pokemons if p.nome == nome_pokemon), None)
    pokedex.pokemons.remove(pokemon)
    pokedex.save()
    print(f"\n❌ Pokemon'{nome_pokemon}' foi removido!")


#-------------CRUD ataque-------------

def criar_ataque():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    nome_pokemon = input("Digite o nome do pokemom: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:

            nome = input("Nome do ataque: ")
            tipo = input("Tipo do ataque: ")
            poder = int(input("Dano do ataque: "))
            efeito = input("Efeito do ataque: ")

            novo_ataque = Ataques(nome=nome,tipo = tipo,poder=poder,efeito=efeito)
            pokemon.ataques.append(novo_ataque)
            pokedex.save()

            print(f"✅ Ataque '{nome}' adicionada ao pokemon {pokemon.nome}!")
            return
    print("⚠️ Pokemon não encontrado!")


def listar_ataques_pokemon():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    nome_pokemon = input("Digite o nome do pokemom: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:
            print(f"\n Ataques do pokemon '{pokemon.nome}':")
            if not pokemon.ataques:
                print("   (pokemon sem ataques)")
            for ataque in pokemon.ataques:
                 print(f"   🎆 {ataque.nome} - Tipo: {ataque.tipo}, Poder: {ataque.poder}, Efeito: {ataque.efeito}")
            return

    print("⚠️ Pokemon não encontrado!")


def atualizar_ataque():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    nome_pokemon = input("Digite o nome do pokemom: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:
            print("\nAtaques disponíveis:")
            for  ataque in pokemon.ataques:
                print(f"{ataque.nome} (Tipo: {ataque.tipo}, Poder: {ataque.poder}, Efeito: {ataque.efeito})")
            escolha = input("Digite o ataque que deseja atualizar: ")
            
            ataque_selecionado = next((a for a in pokemon.ataques if a.nome == escolha), None)
            if not ataque_selecionado:
                print("⚠️ Ataque não encontrado!")
                return
            novo_nome = input(f"Novo nome (Enter para manter '{ataque_selecionado.nome}'): ") or ataque_selecionado.nome
            novo_tipo = input(f"Novo tipo (Enter para manter '{ataque_selecionado.tipo}'): ") or ataque_selecionado.tipo
            novo_poder = input(f"Novo poder (Enter para manter '{ataque_selecionado.poder}'): ") or ataque_selecionado.poder
            novo_efeito = input(f"Novo efeito (Enter para manter '{ataque_selecionado.efeito}'): ") or ataque_selecionado.efeito

            ataque_selecionado.nome = novo_nome
            ataque_selecionado.tipo = novo_tipo
            ataque_selecionado.poder = int(novo_poder)
            ataque_selecionado.efeito = novo_efeito

            pokedex.save()
        print(f"\n✅ Ataque '{ataque_selecionado.nome}' atualizado com sucesso no pokemon '{pokemon.nome}'!")


def deletar_ataque():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    nome_pokemon = input("Digite o nome do pokemom: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:
            print("\nAtaques disponíveis:")
            for  ataque in pokemon.ataques:
                print(f"{ataque.nome} (Tipo: {ataque.tipo}, Poder: {ataque.poder}, Efeito: {ataque.efeito})")
            escolha = input("Digite o ataque que deseja atualizar: ")
            
            ataque_selecionado = next((a for a in pokemon.ataques if a.nome == escolha), None)
            if not ataque_selecionado:
                print("⚠️ Ataque não encontrado!")
                return
            pokemon.ataques.remove(ataque_selecionado)
            pokedex.save()
            print(f"\n❌ O ataque '{ataque_selecionado.nome}' foi removido do Pokémon 🐉 {pokemon.nome}!")

# ----------CRUD regiao------------
def criar_regiao():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    nome_pokemon = input("Digite o nome do pokemom: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:

            nome = input("Nome da regiao: ")
            clima = input("Clima da regiao: ")
            vegetacao = input("Vegetacao: ")
            
            nova_regiao = Regiao(nome=nome,clima = clima,vegetacao=vegetacao)
            pokemon.regiao.append(nova_regiao)
            pokedex.save()

            print(f"✅ Regiao '{nome}' adicionada ao pokemon {pokemon.nome}!")
            return
    print("⚠️ Pokemon não encontrado!")


def listar_regiao_pokemon():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    nome_pokemon = input("Digite o nome do pokemom: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:
            print(f"\n🌍 Regioes do pokemon '{pokemon.nome}':")
            if not pokemon.regiao:
                print("   (pokemon sem regiao cadastrada)")
            for regiao in pokemon.regiao:
                print(f"   📍 {regiao.nome} (Clima: {regiao.clima}, Vegetação: {regiao.vegetacao})")
            return

    print("⚠️ Pokemon não encontrado!")


def atualizar_regiao():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    
    nome_pokemon = input("Digite o nome do pokemon: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:
            print("\n🌍 Regiões disponíveis:")
            for regiao in pokemon.regiao:
                print(f"   📍 {regiao.nome} (Clima: {regiao.clima}, Vegetação: {regiao.vegetacao})")

            escolha = input("Digite o nome da região que deseja atualizar: ")
            regiao_selecionada = next((r for r in pokemon.regiao if r.nome == escolha), None)

            if not regiao_selecionada:
                print("⚠️ Região não encontrada!")
                return

            novo_nome = input(f"Novo nome (Enter para manter '{regiao_selecionada.nome}'): ") or regiao_selecionada.nome
            novo_clima = input(f"Novo clima (Enter para manter '{regiao_selecionada.clima}'): ") or regiao_selecionada.clima
            nova_vegetacao = input(f"Nova vegetação (Enter para manter '{regiao_selecionada.vegetacao}'): ") or regiao_selecionada.vegetacao

            regiao_selecionada.nome = novo_nome
            regiao_selecionada.clima = novo_clima
            regiao_selecionada.vegetacao = nova_vegetacao

            pokedex.save()
            print(f"\n✅ Região '{regiao_selecionada.nome}' atualizada com sucesso no Pokémon '{pokemon.nome}'!")


def deletar_regiao():
    listar_pokedex()
    nome_pokedex = input("Digite o nome da pokedex: ")
    pokedex = Pokedex.objects(nomePokedex=nome_pokedex).first()
    if not pokedex:
        print("⚠️ Pokedex não encontrada!")
        return
    
    for pokemon in pokedex.pokemons:
        print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
    
    nome_pokemon = input("Digite o nome do pokemon: ")
    for pokemon in pokedex.pokemons:
        if pokemon.nome == nome_pokemon:
            print("\n🌍 Regiões disponíveis:")
            for regiao in pokemon.regiao:
                print(f"   📍 {regiao.nome} (Clima: {regiao.clima}, Vegetação: {regiao.vegetacao})")

            escolha = input("Digite o nome da região que deseja atualizar: ")
            regiao_selecionada = next((r for r in pokemon.regiao if r.nome == escolha), None)

            if not regiao_selecionada:
                print("⚠️ Região não encontrada!")
                return
            

            pokemon.regiao.remove(regiao_selecionada)
            pokedex.save()
            print(f"\n❌ A regiao'{regiao_selecionada.nome}' foi removido do Pokémon 🐉 {pokemon.nome}!")


# -----Consultas ------

def listar_tudo():
    print("\n📋 Todas as pokedex:")
    for pokedex in Pokedex.objects:
        print(f"\n📱 {pokedex.nomePokedex} (Proprietário: {pokedex.nomeProprietario})")
        for pokemon in pokedex.pokemons:
            print(f"   🐉 {pokemon.nome} - Tipo: {pokemon.tipo}, PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg")
            for ataque in pokemon.ataques:
                print(f"      🎆 {ataque.nome} ")
            for regiao in pokemon.regiao:
                print(f"      🗾 Região: {regiao.nome}")

# Consultar por regiao

def consultar_por_regiao():
    nome_regiao = input("Digite o nome da região: ")

    resultados = []
    for pokedex in Pokedex.objects:
        for pokemon in pokedex.pokemons:
            for regiao in pokemon.regiao:
                if regiao.nome.lower() == nome_regiao.lower():
                    resultados.append((pokedex.nomePokedex, pokemon.nome, regiao))

    if resultados:
        print(f"\n🌍 Pokémon encontrados na região '{nome_regiao}':")
        for nome_pokedex, nome_pokemon, regiao in resultados:
            print(f"📕 Pokedex: {nome_pokedex} | 🐉 Pokémon: {nome_pokemon} "
                  f"| Clima: {regiao.clima}, Vegetação: {regiao.vegetacao}")
    else:
        print(f"⚠️ Nenhum Pokémon encontrado na região '{nome_regiao}'.")

#consultar por tipo de pokemon
def consultar_por_tipo():
    tipo_pokemon = input("Digite o tipo do Pokémon: ")

    resultados = []
    for pokedex in Pokedex.objects:
        for pokemon in pokedex.pokemons:
            if pokemon.tipo.lower() == tipo_pokemon.lower():
                resultados.append((pokedex.nomePokedex, pokemon))

    if resultados:
        print(f"\n🔎 Pokémon do tipo '{tipo_pokemon}':")
        for nome_pokedex, pokemon in resultados:
            print(f"📕 Pokedex: {nome_pokedex} | 🐉 {pokemon.nome} "
                  f"(PS: {pokemon.ps}, Peso: {pokemon.peso:.2f}kg)")
    else:
        print(f"⚠️ Nenhum Pokémon do tipo '{tipo_pokemon}' encontrado.")



def menu():
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1 - Criar Pokedex")
        print("2 - Atualizar Pokedex")
        print("3 - Deletar pokedex")
        print("4 - Listar Pokedex")

        print("\n5 - Criar Pokemon")
        print("6 - Atualizar pokemon")
        print("7 - Deletar pokemon")
        print("8 - Listar pokemon")


        print("\n9 - Criar Ataque")
        print("10 - Atualizar Ataque")
        print("11 - Deletar Ataque")
        print("12 - Listar Ataque")

        print("\n13 - Criar Regiao")
        print("14 - Atualizar Regiao")
        print("15 - Deletar Regiao")
        print("16 - Listar Regiao")

        print("\n17 - Listar tudo")
        print("18 - Consultar por regiao")
        print("19 - Consultar por tipo")

        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            criar_pokedex()
        elif opcao == "2":
            atualizar_pokedex()
        elif opcao == "3":
            deletar_pokedex()
        elif opcao == "4":
            listar_pokedex()


        elif opcao == "5":
            criar_pokemon()
        elif opcao == "6":
            atualizar_pokemon()
        elif opcao == "7":
            deletar_pokemon()
        elif opcao == "8":
            listar_pokemons()


        elif opcao == "9":
            criar_ataque()
        elif opcao == "10":
            atualizar_ataque()
        elif opcao == "11":
            deletar_ataque()
        elif opcao == "12":
            listar_ataques_pokemon()


        elif opcao == "13":
            criar_regiao()
        elif opcao == "14":
            atualizar_regiao()
        elif opcao == "15":
            deletar_regiao()
        elif opcao == "16":
            listar_regiao_pokemon()


        elif opcao == "17":
            listar_tudo()
        elif opcao == "18":
            consultar_por_regiao()
        elif opcao == "19":
            consultar_por_tipo()

        elif opcao == "0":
            print("Fechando aplicacao...")
            break
        else:
            print("⚠️ Opção inválida! Tente novamente.")

if __name__ == "__main__":
    menu()
    
