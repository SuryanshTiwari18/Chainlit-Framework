import chainlit as cl
from llm_client import LLMClient
from google.genai import types

# Initialize
llm_client = LLMClient()

@cl.on_chat_start
async def start():
    # Create a new chat session for this user
    chat = llm_client.create_chat()
    cl.user_session.set("chat", chat)
    
    await cl.Message(content="Bon Appétit! I am your Master Chef. What are we cooking today?").send()

@cl.on_message
async def main(message: cl.Message):
    chat = cl.user_session.get("chat")
    user_input = message.content
    
    msg = cl.Message(content="")
    await msg.send()
    
    # Send user message
    # We need to handle the loop manually: 
    # 1. Send input
    # 2. Check for tool calls or text
    # 3. If tool call -> Execute -> Send result -> Repeat
    # 4. If text -> Stream
    
    # In google-genai, send_message returns a response. 
    # If we stream, we get chunks.
    # Chunks might contain function calls.
    
    current_response = chat.send_message(user_input) # Start by sending (non-streaming for easier tool logic first? Or stream?)
    # Streaming with manual tool logic is tricky because function calls come in parts.
    # For simplicity and robust UI steps, let's try non-streaming for the tool decision part, 
    # OR handle the response parts carefully.
    
    # Actually, the most robust way for "Chainlit Step" is to inspect the response. 
    # If `current_response` has `function_calls`, we loop.
    
    while True:
        part = current_response.candidates[0].content.parts[0]
        
        # Check for function call
        if part.function_call:
            fc = part.function_call
            fname = fc.name
            args = fc.args
            
            # Create a step
            async with cl.Step(name=fname, type="tool") as step:
                step.input = args
                step.output = "Fetched recipe data." # placeholder
                
                # Execute
                tool_func = llm_client.tool_map.get(fname)
                if tool_func:
                    # Convert args to dict if needed, google-genai gives dict-like
                    # API wrapper expects 'query' string usually
                    # args is usually a dict key-value
                    
                    # Assuming basic args extraction
                    query_arg = args.get('query')
                    
                    # Execute
                    result = await cl.make_async(tool_func)(query=query_arg)
                    step.output = f"Found {len(result)} recipes."
                    
                    # Send result back to Gemini
                    # We use `chat.send_message` with the function response
                    # Construct the response part
                    
                    # google-genai usage for function response:
                    # We need to send a message with 'role': 'tool', parts=[FunctionResponse]
                    
                    function_response_part = types.Part.from_function_response(
                        name=fname,
                        response={'result': result}
                    )
                    
                    current_response = chat.send_message(function_response_part)
                    
                    # Remove the step from UI to keep it clean as per user request
                    await step.remove()
                else:
                    step.output = "Error: Tool not found."
                    break # Should handle gracefully
        else:
            # Text response (final answer)
            # We can stream this now if we want, but since we already got the full response object,
            # we just print it. To support "streaming chef commentary", we would need to switch to `send_message_stream`
            # and detect function calls in the stream. That's more complex.
            # For now, let's just output the text.
            text = part.text
            msg.content = text
            await msg.update()
            break

