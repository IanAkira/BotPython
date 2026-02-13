import json
from difflib import get_close_matches

def load_knowledge_base(file_path: str) -> dict:
    with open(file_path, 'r') as file:
        data: dict = json.load(file)
    return data


def save_knowledge_base(file_path: str, data: dict):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def find_best_match(user_pergunta: str, perguntas: list[str]) -> str | None:
    matches: list = get_close_matches(user_pergunta, perguntas, n=1 , cutoff=0.6)
    return matches[0] if matches else None


def get_resposta_for_pergunta(pergunta: str, knowledge_base: dict) -> str | None:
    for q in knowledge_base["perguntas"]:
        if q["pergunta"] == pergunta:
            return q["resposta"]
        
def chat_bot():
    knowledge_base : dict = load_knowledge_base('knowledge_base.json')

    while True:
        user_input: str = input('Você: ')

        if user_input.lower() == 'quit':
            break

        best_match: str | None = find_best_match(user_input, [q["pergunta"] for q in knowledge_base["perguntas"]])

        if best_match:
            resposta: str = get_resposta_for_pergunta(best_match, knowledge_base)
            print(f'Bot: {resposta}')
        else:
            print(f'Bot: eu não faço ideia do que você ta falando, vc pode me explicar como eu deveria reagir a isso?')
            new_resposta: str = input('Digite "skip" para pular essa resposta ou responda a pergunta: ')

            if new_resposta.lower() !='skip':
                knowledge_base["perguntas"].append({"pergunta": user_input, "resposta": new_resposta})
                save_knowledge_base('knowledge_base.json', knowledge_base)
                print ('Bot: Agradeço.')



if __name__ == "__main__":
    chat_bot()