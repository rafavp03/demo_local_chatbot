from services.llm.context_manager import ContextManager

class Settings:
    def __init__(self, app):
        self.app = app
        self.manager = ContextManager()
        self.mobile = False

page_settings = Settings(app=None)
