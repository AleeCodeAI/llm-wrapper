# LLMWrapper

## Introduction

**LLMWrapper** is a comprehensive, lightweight Python wrapper for making Large Language Model (LLM) API calls. It simplifies interactions with various LLM providers through a unified interface, providing robust error handling, caching, retry mechanisms, and logging capabilities. Whether you're building AI-powered applications, chatbots, or data processing pipelines, LLMWrapper offers a reliable and efficient way to integrate LLM functionality into your projects.

## About the Developer

Hi! I'm a 17-year-old aspiring AI engineer passionate about leveraging artificial intelligence to solve real-world problems. This project represents my exploration into practical AI development, focusing on creating clean, reusable code that makes advanced AI technologies more accessible to developers. Through LLMWrapper, I'm learning about API design, error handling, performance optimization, and the challenges of building production-ready AI tools.

## Why This Project Exists

In the rapidly evolving landscape of AI development, integrating Large Language Models into applications can be complex and error-prone. Many developers face challenges such as:

- **API Complexity**: Different providers have varying authentication methods, request formats, and response structures
- **Error Handling**: Network issues, rate limits, and API errors require robust retry and fallback mechanisms
- **Performance**: Repeated API calls for similar queries waste resources and increase costs
- **Logging and Monitoring**: Tracking API usage and debugging issues in production environments

LLMWrapper addresses these challenges by providing a unified, feature-rich wrapper that handles the heavy lifting, allowing developers to focus on building their applications rather than wrestling with API intricacies.

## Repository Structure

```
LLMWrapper/
├── main.py                 # Main entry point with example usage
├── credentials.py          # Configuration and environment variable management
├── pyproject.toml          # Project dependencies and metadata
├── README.md              # This file
├── decorator/             # Custom decorators for enhanced functionality
│   ├── __init__.py
│   ├── decorators.py      # Retry, logging, and caching decorators
│   └── __pycache__/
├── LLM/                   # Core LLM functionality
│   ├── __init__.py
│   ├── llm_call.py        # Main LLMCall class and API integration
│   └── __pycache__/
└── __pycache__/           # Python bytecode cache
```

## Libraries and Technologies Used

### Core Dependencies
- **OpenAI Python SDK** (`openai>=2.24.0`): Official client for OpenAI API and compatible services like OpenRouter
- **Pydantic** (`pydantic>=2.12.5`): Data validation and settings management with type hints
- **Pydantic Settings** (`pydantic-settings>=2.13.1`): Environment variable loading and configuration

### Development Tools
- **IPython Kernel** (`ipykernel>=7.2.0`): Installed for interactive Jupyter terminal development

### Technologies
- **Python 3.14+**: Modern Python with advanced type hints and async capabilities
- **OpenRouter API**: Unified API gateway supporting multiple LLM providers (OpenAI, Anthropic, Google, etc.)

## Features

### Comprehensive LLM Call Wrapper
LLMWrapper provides a complete solution for LLM API interactions:

- **Unified Interface**: Single class for multiple LLM providers
- **Structured Responses**: Pydantic models for type-safe response handling
- **Error Handling**: Custom exceptions with detailed error information
- **Model Selection**: Easy switching between different models (GPT-4, Claude, Gemini, etc.)

### Performance Optimizations
- **Intelligent Caching**: Automatic response caching to reduce API calls and costs
- **Retry Mechanism**: Configurable retry logic for transient failures
- **Connection Management**: Efficient API connection handling

### Monitoring and Debugging
- **Comprehensive Logging**: Detailed request/response logging with colored output
- **Usage Tracking**: Token usage and cost monitoring
- **Response Metadata**: Complete response information including model, tokens, and finish reasons

### Reliability Features
- **Timeout Handling**: Configurable request timeouts
- **Rate Limit Management**: Built-in respect for API rate limits
- **Exception Wrapping**: Clean error propagation with context

## Quick Start

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/AleeCodeAI/LLMWrapper.git
   cd LLMWrapper
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   # or if using poetry:
   poetry install
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENROUTER_URL=https://openrouter.ai/api/v1
   TEMPERATURE=0.7
   MAX_TOKENS=500
   ```

### Basic Usage

```python
from LLM.llm_call import LLMCall, APIError

# Create an LLM instance
llm = LLMCall.gpt_4(
    user_prompt="Explain quantum computing in simple terms",
    system_prompt="You are a helpful assistant."
)

try:
    response = llm.generate_response()
    print(response)
except APIError as e:
    print(f"Error: {e}")
```

### Advanced Usage

```python
# Using different models
claude_llm = LLMCall.claude_3_haiku(
    user_prompt="Write a haiku about AI",
    system_prompt="You are a creative poet."
)

# Prompt rewriting
clear_prompt = LLMCall.rewrite_prompt("what is ml?")
print(clear_prompt)  # "What is machine learning?"
```

## Configuration

### Environment Variables
- `OPENROUTER_API_KEY`: Your OpenRouter API key (required)
- `OPENROUTER_URL`: API base URL (default: https://openrouter.ai/api/v1)
- `TEMPERATURE`: Response creativity (0.0-1.0, default: 0.7)
- `MAX_TOKENS`: Maximum response length (default: 500)

### Customization
Modify settings in `credentials.py` or extend the `LLMCall` class for additional providers.

**Note**: This project uses the OpenRouter API. Ensure you have an OpenRouter API key and update the relevant configurations in `credentials.py` and `llm_call.py` as needed.

## Contributing

Contributions are welcome! This project is a learning experience, and I appreciate any feedback or improvements. Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

Areas for contribution:
- Additional LLM provider support
- Enhanced caching strategies
- Performance optimizations
- Documentation improvements
- Test coverage

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- OpenRouter for providing a unified API gateway
- OpenAI, Anthropic, and Google for their excellent LLM models
- The Python community for amazing libraries like Pydantic and OpenAI SDK

## Contact

Feel free to reach out if you have questions, suggestions, or just want to chat about AI development!

---

*Built with passion by a 17-year-old AI enthusiast*</content>
<parameter name="filePath">d:\LLMWrapper\README.md
