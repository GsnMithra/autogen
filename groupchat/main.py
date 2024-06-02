import autogen

if __name__ == "__main__":
    config_list = [
        {
            "model": "llama3",
            "base_url": "http://localhost:11434/v1",
            "api_key": "ollama",
        }
    ] 

    llm_config = {
        "cache_seed": 41,
        "temperature": 0,
        "config_list": config_list,
        "timeout": 120,
    }


