EXIT_CALLBACK: function = None

def safe_init(exit_callback: function):
    global EXIT_CALLBACK
    EXIT_CALLBACK = exit_callback

# Wraps input(), invokes specified callback on exit.
def safe_input(text: str, exit_callback: function = EXIT_CALLBACK) -> str | None:
    try:
        inp = input(text)
    except KeyboardInterrupt:
        if exit_callback != None:
            print(f"Called {exit_callback}") # TODO: infer EXIT_CALLBACK
            exit_callback()
        return
    else:
        return inp