from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen = True)
class ModelConfig:
    model_name:str = 'mock'
    temperature : float = 0.7
    max_tokens: int = 256


class BaseModel:
    def generate(self, prompt: str, cfg: ModelConfig) -> str:
        raise NotImplementedError

class MockModel(BaseModel):
    def generate(self, prompt: str, cfg: ModelConfig) -> str:
        ##

        return (
            f"[MOCK:{cfg.model_name}] temp = {cfg.temperature} max_tokens = {cfg.max_tokens}"
            f"PROMPT: \n{prompt}\n"
            f"RESPONSEL \nThis is a mock response."
        )


def get_model(cfg: ModelConfig) -> BaseModel:

    return MockModel()