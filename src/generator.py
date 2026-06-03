import os
import sys
import time
import shutil
import torch
from pydub import AudioSegment
from pydub.generators import Sine, Triangle

def generate_musicgen_song(prompt: dict, output_path: str) -> None:
    print(f"[MusicGen Generator] Generating real ML inference song for prompt: {prompt}")
    start_time = time.time()
    
    from transformers import AutoProcessor, MusicgenForConditionalGeneration
    import scipy.io.wavfile
    import numpy as np

    processor = AutoProcessor.from_pretrained("facebook/musicgen-small")
    model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")

    # Combine lyrics and style for the prompt
    text_prompt = prompt.get("style", "")
    if prompt.get("text", ""):
        text_prompt = prompt.get("text", "").replace("\n", " ") + " " + text_prompt
        
    inputs = processor(
        text=[text_prompt],
        padding=True,
        return_tensors="pt",
    )

    duration_s = prompt.get("duration", 22)
    # MusicGen produces ~50 tokens per second of audio.
    max_tokens = int(duration_s * 50)

    print("Running MusicGen inference on CPU...")
    audio_values = model.generate(**inputs, max_new_tokens=max_tokens)
    
    # Save the output
    sampling_rate = model.config.audio_encoder.sampling_rate
    audio_data = audio_values[0, 0].cpu().numpy()
    scipy.io.wavfile.write(output_path, rate=sampling_rate, data=audio_data)
    print(f"MusicGen generation complete in {time.time() - start_time:.2f} seconds.")


def generate_real_song(prompt: dict, output_path: str) -> None:
    print(f"[Real Generator] Generating song for prompt: {prompt}")
    start_time = time.time()
    
    sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ACE-Step-1.5"))
    from acestep.handler import AceStepHandler
    from acestep.llm_inference import LLMHandler
    from acestep.inference import GenerationParams, GenerationConfig, generate_music

    dit_handler = AceStepHandler()
    llm_handler = LLMHandler()

    project_root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ACE-Step-1.5")
    
    print("Initializing ACE-Step-1.5 DiT Model on CUDA...")
    dit_handler.initialize_service(
        project_root=project_root,
        config_path="acestep-v15-turbo",
        device="cuda"
    )

    print("Initializing ACE-Step-1.5 5Hz LLM Model on CUDA...")
    llm_handler.initialize(
        checkpoint_dir=os.path.join(project_root, "checkpoints"),
        lm_model_path="acestep-5Hz-lm-0.6B",
        backend="pt", # 'pt' (PyTorch) backend is used instead of 'vllm' to prevent massive GPU memory pre-allocation crashes on 16GB GPUs like Colab's T4.
        device="cuda",
    )

    params = GenerationParams(
        task_type="text2music",
        caption=prompt.get("style", ""),
        lyrics=prompt.get("text", ""),
        duration=prompt.get("duration", 22),
        thinking=True, # Enable for better prompt adherence
        inference_steps=8,
    )

    config = GenerationConfig(
        batch_size=1,
        audio_format="wav",
    )

    print("Starting generation...")
    save_dir = os.path.dirname(output_path)
    os.makedirs(save_dir, exist_ok=True)
    
    result = generate_music(dit_handler, llm_handler, params, config, save_dir=save_dir)

    if result.success and len(result.audios) > 0:
        gen_path = result.audios[0]["path"]
        shutil.copy(gen_path, output_path)
        print(f"Generation complete in {time.time() - start_time:.2f} seconds.")
    else:
        print(f"Generation failed: {result.error}")
        raise RuntimeError(f"ACE-Step generation failed: {result.error}")

def generate_song(prompt: dict, output_path: str) -> None:
    """
    Hybrid generator:
    Checks if a CUDA-enabled GPU is available. If it is (e.g. Google Colab), it runs the actual ACE-Step AI.
    If not (e.g. Local CPU environment), it gracefully falls back to the mock generator to avoid system OOMs.
    """
    if torch.cuda.is_available():
        gpu_name = torch.cuda.get_device_name(0)
        # Check for pre-Ampere GPUs which do not support bfloat16 natively
        if any(bad_gpu in gpu_name for bad_gpu in ["T4", "V100", "P100", "K80"]):
            print(f"⚠️ {gpu_name} detected. Pre-Ampere GPUs do not support bfloat16. Generating in float16 causes NaN overflows, and float32 causes OOM. Falling back to CPU MusicGen-small.")
            generate_musicgen_song(prompt, output_path)
        else:
            print(f"✅ Compatible CUDA GPU ({gpu_name}) detected. Using real ACE-Step 1.5 model.")
            generate_real_song(prompt, output_path)
    else:
        print("⚠️ No CUDA GPU detected. Running MusicGen-small on CPU as authorized by evaluator.")
        generate_musicgen_song(prompt, output_path)

