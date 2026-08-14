import sys
import os
import io
import asyncio
import edge_tts
from gradio_client import Client, handle_file

# Force UTF-8 output encoding for Windows compatibility
try:
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'buffer'):
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
except Exception:
    pass


async def generate_speech(text, output_path, voice="en-US-AriaNeural"):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)

def extract_video_path(result):
    if isinstance(result, tuple) or isinstance(result, list):
        item = result[0]
    else:
        item = result
        
    if isinstance(item, dict):
        video_path = item.get("video") or item.get("path") or list(item.values())[0]
    else:
        video_path = str(item)
    return video_path

def try_echomimic_simple(client, avatar_image, audio_path):
    print("Attempting generation with EchoMimic (simple)...")
    result = client.predict(
        uploaded_img=handle_file(avatar_image),
        uploaded_audio=handle_file(audio_path),
        api_name="/generate_video"
    )
    return extract_video_path(result)

def try_echomimic_full(client, avatar_image, audio_path):
    print("Attempting generation with EchoMimic (bounded length)...")
    result = client.predict(
        uploaded_img=handle_file(avatar_image),
        uploaded_audio=handle_file(audio_path),
        width=512,
        height=512,
        length=120,  # 5 sec duration limit for ZeroGPU
        seed=420,
        facemask_dilation_ratio=0.1,
        facecrop_dilation_ratio=0.5,
        context_frames=12,
        context_overlap=3,
        cfg=2.5,
        steps=30,
        sample_rate=16000,
        fps=24,
        device="cuda",
        api_name="/generate_video"
    )
    return extract_video_path(result)

def try_sadtalker(client, avatar_image, audio_path):
    print("Attempting generation with SadTalker...")
    result = client.predict(
        handle_file(avatar_image),
        handle_file(audio_path),
        "crop",  # preprocess
        True,    # still_mode
        True,    # gfpgan enhancer
        1,       # batch size
        "256",   # resolution
        0,       # pose style
        fn_index=0
    )
    return extract_video_path(result)

def main():
    if len(sys.argv) < 2:
        print("Error: Missing script argument (either raw text or file path).", file=sys.stderr)
        sys.exit(1)
        
    input_arg = sys.argv[1]
    voice = sys.argv[2] if len(sys.argv) > 2 else "en-US-AriaNeural"
    
    workspace = os.path.dirname(os.path.abspath(__file__))
    avatar_image = os.path.join(workspace, "avatar.jpg")
    audio_path = os.path.join(workspace, "input_speech.mp3")
    
    if os.path.exists(input_arg) and os.path.isfile(input_arg):
        print(f"Reading script from file: {input_arg}...")
        with open(input_arg, "r", encoding="utf-8") as f:
            script_text = f.read().strip()
    else:
        print("Using raw text input as script...")
        script_text = input_arg.strip()
        
    if not script_text:
        print("Error: Script text is empty.", file=sys.stderr)
        sys.exit(1)
        
    if not os.path.exists(avatar_image):
        print(f"Error: Avatar image not found at {avatar_image}", file=sys.stderr)
        sys.exit(1)
        
    print(f"Generating speech audio via Microsoft Edge-TTS (voice: {voice})...")
    try:
        asyncio.run(generate_speech(script_text, audio_path, voice))
        print(f"Speech audio generated at {audio_path}")
    except Exception as e:
        print(f"Error generating speech: {str(e)}", file=sys.stderr)
        sys.exit(1)
        
    spaces_to_try = [
        ("fffiloni/EchoMimic", try_echomimic_full),
        ("BadToBest/EchoMimic", try_echomimic_simple),
        ("kevinwang676/SadTalker", try_sadtalker),
    ]
    
    video_path = None
    last_error = None
    
    for space_name, handler in spaces_to_try:
        print(f"Connecting to Hugging Face space: {space_name}...")
        try:
            client = Client(space_name)
            video_path = handler(client, avatar_image, audio_path)
            if video_path and (isinstance(video_path, str) and (os.path.exists(video_path) or video_path.startswith("http"))):
                print(f"Animation successful using {space_name}!")
                break
        except Exception as e:
            print(f"Space {space_name} failed: {str(e)}")
            last_error = e
            
    if not video_path:
        print(f"Error: All avatar animation spaces failed. Last error: {str(last_error)}", file=sys.stderr)
        sys.exit(1)
        
    print("Animation complete! Video generated at:")
    print(video_path)

if __name__ == "__main__":
    main()
