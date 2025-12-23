from llama_cpp import Llama

class LLMManager:
    _extractor = None

    @classmethod
    def get_extractor(cls):
        if cls._extractor is None:
            cls._extractor = Llama(
                model_path="./models/llama-3.1-8b-q4.gguf",
                n_ctx=4096,
                n_threads=8,
            )
        return cls._extractor
