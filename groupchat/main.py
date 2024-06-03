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
        "cache_seed": None,
        "temperature": 0,
        "config_list": config_list,
        "timeout": 120,
    }

    proxy = autogen.UserProxyAgent(
        name="Admin",
        system_message="""
            A human admin. Interact with the planner to discuss the plan. Plan execution needs to be approved 
            by this admin.
        """,
        code_execution_config={
            "work_dir": "code",
            "use_docker": False
        }
    )

    engineer = autogen.AssistantAgent(
        name="Engineer",
        llm_config=llm_config,
        system_message="""Engineer. You follow an approved plan. Make sure you save code to disk.  You write python/shell 
        code to solve tasks. Wrap the code in a code block that specifies the script type and the name of the file to 
        save to disk.""",
    )

    scientist = autogen.AssistantAgent(
        name="Scientist",
        llm_config=llm_config,
        system_message="""Scientist. You follow an approved plan. You are able to categorize papers after seeing their 
        abstracts printed. You don't write code.""",
    )

    planner = autogen.AssistantAgent(
        name="Planner",
        system_message="""Planner. Suggest a plan. Revise the plan based on feedback from admin and critic, until admin approval.
    The plan may involve an engineer who can write code and a scientist who doesn't write code.
    Explain the plan first. Be clear which step is performed by an engineer, and which step is performed by a scientist.
    """,
        llm_config=llm_config,
    )

    critic = autogen.AssistantAgent(
        name="Critic",
        system_message="Critic. Double check plan, claims, code from other agents and provide feedback. Check whether the "
                       "plan includes adding verifiable info such as source URL.",
        llm_config=llm_config,
    )
    
    group_chat = autogen.GroupChat(
        agents=[proxy, engineer, scientist, planner, critic], messages=[], max_round=10
    )
    manager = autogen.GroupChatManager(groupchat=group_chat, llm_config=llm_config)

    proxy.initiate_chat(
        manager,
        message="""
        Number of islands in a matrix graph dfs method in Java and run it in the console
    """,
    )
