EXIT_CALLBACK: function = None

def safe_init(exit_callback: function):
    global EXIT_CALLBACK
    EXIT_CALLBACK = exit_callback

# Wraps input(), invokes specified callback on exit.
def safe_input(text: str, exit_callback: function = EXIT_CALLBACK) -> tuple[str, bool]:
    try:
        return (input(text), False)
    except KeyboardInterrupt:
        if exit_callback != None:
            exit_callback()
        return ("", True)