# Voice-assistant

A CLI tool for MacOS that allow use any AI via API,
take input by voice and get voice action output.


# Requirements

    Python > 3.14.0
    MacOS > 25


# Installation 

    1) cd ~
    2) git clone https://github.com/Zakharik-Students/voice-assistant.git
    3) cd voice-assistant
    4) python3 -m venv .my-env
    5) pip install -r requirements.txt


# Progect structure

    src/
        config.py       # contain names and links
        record.py       # make record -> path to WAV file
        stt.py          # become record to text  -> text
        llm.py          # make request  -> text 
        tts.py          # become text to speach 
        interface.py    # contain messages and interface (rich lib)
        __init__.py
        cli.py          # main loop and contain current session history
    main.py
    requirements.txt
    .env.exmple
    .gitignore
    README.md
    

# Instruction

    1) cd ~/voice-assistant
    2) source .my-env/bin/activate
    3) fill your API key in .env.example and save file as .env
    4) fill your model_name and line in src/config 
       (default - deep_seek)
    5) python3 main.py
    6) press any key to start and stop recording
    7) press Ctrl + C to stop proggram


# Funct descript

    1) cli contain main funct (loop) which calls modules ->
    2) -> record contain get_record funct (by sounddevice) ->
    1) -> STT use standart mac_os tools for speech-to-text -> 
    4) -> LLM create request to AI and get response ->
    5) -> TTS use subprocces and "say" command to voice action 
    3) interface contain functs for user cli interface (rich lib) 
    

