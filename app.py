# import gradio as gr
# from env.environment import EcommerceEnv
# from env.models import Action

# env = EcommerceEnv("data/orders.json")
# state = env.reset()

# def act(action_type, message):
#     global state
#     action = Action(type=action_type, message=message)
#     state, reward, done, _ = env.step(action)
#     return state, reward, done

# gr.Interface(
#     fn=act,
#     inputs=["text", "text"],
#     outputs=["json", "number", "text"],
#     title="E-commerce Support Agent (OpenEnv)"
# ).launch()

gr.Interface(
    fn=act,
    inputs=["text", "text"],
    outputs=["json", "number", "text"],
    title="E-commerce Support Agent (OpenEnv)"
).launch(server_name="0.0.0.0", server_port=7860)