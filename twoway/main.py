import autogen

if __name__ == "__main__":
    config_list = [
        {
            "model": "llama3",
            "base_url": "http://localhost:11434/v1",
            "api_key": "ollama",
        }
    ]

    assistant = autogen.AssistantAgent ("assistant", llm_config={
        "config_list": config_list,
        "temperature": 0,
        "cache_seed": 41,
        "timeout": 120,
    })
    
    user_proxy = autogen.UserProxyAgent(
        "user_proxy", 
        code_execution_config=
            {
                "work_dir": "coding",
                "use_docker": False,
            },
        human_input_mode="ALWAYS"
        # ALWAYS: will get prompt every single time
        # NEVER: would never get a prompt
        # TERMINATE: after everything ends, we get prompt
    )

    user_proxy.initiate_chat(assistant, message="Plot a chart of META and TESLA stock price change.")
