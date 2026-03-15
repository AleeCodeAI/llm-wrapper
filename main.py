from LLM.llm_call import LLMCall, APIError

if __name__ == "__main__":
    user_prompt = "difference between machine learning and deep learning"
    system_prompt = "You are a helpful assistant."

    llm = LLMCall.gpt_4(user_prompt, system_prompt)

    try:
        for _ in range(3):  # Second and third call should be served from cache
            result = llm.generate_response()
            print(result)
            print("=" * 50)

    except APIError as e:
        print("LLM request failed.")
        print(e)