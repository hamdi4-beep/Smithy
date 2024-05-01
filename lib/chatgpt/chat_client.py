import openai

from lib.tools.standard import *

openai_client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))


class ChatGPTMessage:
    def __init__(self, role: str, content: str) -> None:
        self.role = role
        self.content = content

    @property
    def json(self):
        return {
            'role': self.role,
            'content': self.content
        }


class ChatGPTConversation:
    system_prompt = """
    
    """

    @kaizenify
    def __init__(self, model="gpt-3.5-turbo"):
        # Zots are removed for the moment because of difficulties with the
        # template path
        # self.template_dir = make_path_exist('./', 'prompt_templates')
        # self.template_renderer = TemplateRenderer(template_directory=self.template_dir)
        # self.dna = DNA({},'passthrough.j2')
        # self.zot = Zot(self.template_renderer, self.dna)
        self.model = model
        self.messages = []

    def add_message(self, message: ChatGPTMessage):
        self.messages.append(message)

    def generate_response(self):
        # convert Zot template for usage in conversation
        system_message = {
            "role": "system",
            "content": self.system_prompt
        }

        # Convert message objects to dictionaries
        messages = [msg.json for msg in self.messages]
        messages = [system_message] + messages

        response = openai_client.chat.completions.create(
            model=self.model,
            messages=messages
        )
        # collect the assistant's reply
        return response.choices[0].message.content

    def say(self, text: str):
        message = ChatGPTMessage(role="user", content=text)
        self.add_message(message)
        return self.generate_response()


if __name__ == '__main__':
    chatbot = ChatGPTConversation()
    print(chatbot.say("Hello!"))
