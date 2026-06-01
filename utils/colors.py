from colorama import Fore, Style, init

init(autoreset=True)


def success(text):
    return f"{Fore.GREEN}[+]{Style.RESET_ALL} {text}"


def error(text):
    return f"{Fore.RED}[-]{Style.RESET_ALL} {text}"


def warning(text):
    return f"{Fore.YELLOW}[!]{Style.RESET_ALL} {text}"


def info(text):
    return f"{Fore.CYAN}[*]{Style.RESET_ALL} {text}"