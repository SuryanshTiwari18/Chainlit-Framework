import chainlit as cl;
from restaurants_data import restaurants;

def search_restaurants(city:str, cuisine:str, budget:int):
    city=city.lower().strip()
    cuisine=cuisine.lower().strip()
    results = []
    for r in restaurants:
        if r['city'] != city:
            continue
        if cuisine not in r['cuisines']:
            continue
        if r['price_for_two'] > budget:
            continue
        results.append(r)
    
    result.sort(lambda x: x['rating'], reverse=True)
    return results


@cl.on_chat_start
async def on_chat_start():
    cl.user.session.set("state", {})
    await cl.Message(
        content=(
            "Hi I'm your Zomato food buddy\n" \
            "Tell me City Cuisine and budget \n" \
            "First tell me city"
        )
    ).send()

@cl.on_message
async def on_message(message:cl.Message):
    state=cl.user_session.get("state", {})

    if "city" not in state:
        state["city"]=message.content.strip()
        cl.user_session.set("state", state)
    
        await cl.Message(
            content=(
                f"Nice ! Searching in **{state['city']}** \n\n"
                "Now tell me a **cuisine** you're interested in "
                "(eg North Indian, Chinese, Italian, etc)"
            )
        ).send()
        return
    
    if "cuisine" not in state:
        state["cuisine"]=message.content.strip()
        cl.user_session.set("state", state)
    
        await cl.Message(
            content=(
                f"Nice ! Searching in **{state['cuisine']}** places in **{state['city']}** \n\n"
                "Now tell me a **budget** you're interested in, eg 500,800,1000"
            )
        ).send()
        return

    if "budget" not in state:
        try:
            budget=int(message.content.strip())
        except ValueError:
            await cl.Message(
                content="Please enter a valid budget"
            ).send()
            return
        
    state['budget']=budget
    cl.user_session.set("state", state)
    city=state['city']
    cuisine=state['cuisine']
    budget=state['budget']

    results=search_restaurants(city, cuisine, budget)

    if not results:    
        await cl.Message(
            content="No results found"
        ).send()
    else:
        lines=[
            f"Found"
        ]
        for r in results[:5]:
            lines.append(

            )
            await cl.Message(content="\n".join(lines)).send()

    state["done"]=True
    cl.user_session.set("state", state)
    return

    if state.get("done"):
        if message.content.lower().strip() == "restart":
            cl.user_session.set("state", {})
            await cl.Message(
                content="New Search"
            ).send()
        else:
            await cl.Message(
                content="Invalid command"
            ).send()



