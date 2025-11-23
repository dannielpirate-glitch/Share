import requests
import threading
from typing import List, Tuple, Optional
import time
import os
from datetime import datetime
import random
from concurrent.futures import ThreadPoolExecutor, as_completed
import queue
import uuid
from time import sleep as sp
from os import system as sm
from datetime import datetime
from rich import print as rp
from bs4 import BeautifulSoup as bsoup
from rich.panel import Panel as pan
from rich.prompt import Prompt as pp

GREEN = '\033[92m'
red = '\033[91m'
WHITE = '\033[1;97m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'
RED = '\033[91m'
r = '\033[0m'
ye = '\033[33m'
wh = '\033[1;37m'
c = '\033[1;36m'

def linex(length: int = 62) -> None:
    print('━' * length)

def clear():
  os.system('clear')

folder_name = "/sdcard/SHARE"
file_names = ["toka.txt", "tokaid.txt", "cok.txt", "cokid.txt", "tokp.txt", "tokpid.txt", "New-toka.txt", "New-tokaid.txt", "New-cok.txt", "New-cokid", "New-tokp.txt"]

if not os.path.exists(folder_name):
    try:
        os.makedirs(folder_name)
        print(f"Folder '{folder_name}' created.")
    except Exception as e:
        print(f"Failed to create folder '{folder_name}': {e}")
else:
    print(f"Folder '{folder_name}' already exists.")

for file_name in file_names:
    file_path = os.path.join(folder_name, file_name)
    if not os.path.exists(file_path):
        try:
            with open(file_path, 'w') as file:
                pass
            print(f"File '{file_path}' created.")
        except Exception as e:
            print(f"Failed to create file '{file_path}': {e}")
    else:
        print(f"File '{file_path}' already exists.")

def count_lines(file_path):
    try:
        with open(file_path, 'r') as file:
            return sum(1 for line in file)
    except FileNotFoundError:
        return 0

def logo():
  print(f"""
                     █▀ █░█ ▄▀█ █▀█ █▀▀
                     ▄█ █▀█ █▀█ █▀▄ ██▄
  """)

def main():
  clear()
  logo()
  overview()
  print(f'   「01」 ━ EXTRACTION           「NONE 2FA」\n   「02」 ━ AUTO SHARE \n   「03」 ━ REMOVE DEAD ACCOUNT\n   「00」 ━ EXIT')
  linex()
  me = input('Choose : ')
  if me == '1' or me == '01':
    start_tool()
  elif me == '2' or me == '02':
    spam_sharev2()
  elif me == '3' or me == '03':
    spam_sharev2()
  elif me == '0' or me == '00':
    linex()
    print('          THANK YOU FOR USING KURAPIKO TOOLS')
    linex()
def overview():
    total_accounts = count_lines("/sdcard/SHARE/toka.txt")
    total_pages = count_lines("/sdcard/SHARE/tokp.txt")
    latest_accounts = count_lines("/sdcard/SHARE/New-toka.txt")
    latest_pages = count_lines("/sdcard/SHARE/New-tokp.txt")
    linex()
    print(f"「OLD」  ━    TOTAL ACCOUNTS: {GREEN}{latest_accounts} {RESET} ┃  TOTAL PAGES: {GREEN}{latest_pages}             {RESET}")
    print(f"「NEW」  ━    TOTAL ACCOUNTS: {GREEN}{total_accounts} {RESET} ┃  TOTAL PAGES: {GREEN}{total_pages}             {RESET}")
    linex()

def get_account_type():
    while True:
        logo()
        linex()
        print("「N」NEW ACCOUNT")
        print("「O」OLD ACCOUNT")
        linex()
        choice = input(f"{YELLOW}IS THIS A NEW ACCOUNT OR OLD ACCOUNT? (new/old): {r}").strip().lower()
        if choice in ['new', 'n', 'N', 'New']:
            return 'new'
        elif choice in ['old', 'o', 'O', 'Old']:
            return 'old'
        else:
            print(f"{red}INVALID INPUT. Please enter new/n or old/o{r}")

def get_user_choice():
    while True:
        choice = input(f"{YELLOW}INPUT Y FOR ACCOUNT, N FOR PAGE, OR D FOR DEFAULT (y/n/d): {r}").strip().lower()
        if choice in ['', 'y', 'yes', 'd', 'default']:
            return 'account'
        elif choice in ['n', 'no']:
            return 'page'
        else:
            print(f"{red}INVALID INPUT. Please enter y/Y/yes/Yes or n/N/no/No or d/D/default/Default{r}")

def Manual():
    clear()
    account_type = get_account_type()
    user_choice = get_user_choice()
    user = input(f"{WHITE}USER ID/EMAIL:{wh} ").strip()
    passw = input(f"{WHITE}PASSWORD:{wh} ").strip()
    
    if not user or not passw:
        print(f"{red}ERROR: Username and password cannot be empty.{r}")
        return
        
    linex()
    cuser(user, passw, user_choice, account_type)

def Auto():
    directory = '/sdcard'
    if not os.path.exists(directory):
        print(f'{red}DIRECTORY {directory} NOT FOUND{r}')
        return
        
    txt_files = [f for f in os.listdir(directory) if f.endswith('.txt')]
    if not txt_files:
        print(f'{red}NO .TXT FILES FOUND IN {directory}{r}')
        return
    
    print(f"\n{WHITE}AVAILABLE TEXT FILES:{wh}")
    for i, filename in enumerate(txt_files, start=1):
        print(f"{c}{r}{i}{c}{wh}  {filename}")

    try:
        linex()
        account_type = get_account_type()
        choice = int(input(f'{WHITE}「Choose」 : {r}'))
        if 1 <= choice <= len(txt_files):
            selected_file = os.path.join(directory, txt_files[choice - 1])
            process_file(selected_file, account_type)
        else:
            print(f'{red}INVALID OPTION.{r}')
    except ValueError:
        print(f'{red}INVALID INPUT. Please enter a number.{r}')

def ManFile():
    clear()
    account_type = get_account_type()
    file_path = input(f'{WHITE}PUT FILE PATH : {r}').strip()
    if os.path.isfile(file_path):
        process_file(file_path, account_type)
    else:
        print(f'{red}FILE LOCATION NOT FOUND{r}')

def process_file(file_path, account_type):
    try:
        user_choice = get_user_choice()
        with open(file_path, 'r') as file:
            threads = []
            for line_num, line in enumerate(file, 1):
                line = line.strip()
                if line and '|' in line:
                    user_pass = line.split('|')
                    if len(user_pass) >= 2:
                        thread = threading.Thread(
                            target=process_single_user, 
                            args=(user_pass[0].strip(), user_pass[1].strip(), user_choice, account_type, line_num)
                        )
                        thread.start()
                        threads.append(thread)
                    else:
                        print(f"{red}INVALID FORMAT IN LINE {line_num}: {line}{r}")
            
            for thread in threads:
                thread.join()
                
    except Exception as e:
        print(f'{red}ERROR READING THE FILE: {e}{r}')

def process_single_user(user, password, user_choice, account_type, line_num=0):
    if not user or not password:
        print(f"{red}SKIPPING LINE {line_num}: Empty username or password{r}")
        return
    cuser(user, password, user_choice, account_type)

def get_page_tokens(access_token):
    try:
        url = "https://graph.facebook.com/me/accounts"
        params = {
            'access_token': access_token,
            'limit': 100
        }
        
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            if 'data' in data and data['data']:
                return data['data']
        return []
    except Exception as e:
        print(f"{red}ERROR GETTING PAGE TOKENS: {e}{r}")
        return []

def cuser(user, passw, user_choice, account_type):
    accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
    data = {
        'adid': f'{uuid.uuid4()}',
        'format': 'json',
        'device_id': f'{uuid.uuid4()}',
        'cpl': 'true',
        'family_device_id': f'{uuid.uuid4()}',
        'credentials_type': 'device_based_login_password',
        'error_detail_type': 'button_with_disabled',
        'source': 'device_based_login',
        'email': user,
        'password': passw,
        'access_token': accessToken,
        'generate_session_cookies': '1',
        'meta_inf_fbmeta': '',
        'advertiser_id': f'{uuid.uuid4()}',
        'currently_logged_in_userid': '0',
        'locale': 'en_US',
        'client_country_code': 'US',
        'method': 'auth.login',
        'fb_api_req_friendly_name': 'authenticate',
        'fb_api_caller_class': 'com.facebook.account.login.protocol.Fb4aAuthHandler',
        'api_key': '62f8ce9f74b12f84c123cc23437a4a32',
    }
    
    headers = {
        'User-Agent': "Dalvik/2.1.0 (Linux; U; Android 8.0.0; SM-A720F Build/R16NW) [FBAN/Orca-Android;FBAV/196.0.0.29.99;FBPN/com.facebook.orca;FBLC/en_US;FBBV/135374479;FBCR/SMART;FBMF/samsung;FBBD/samsung;FBDV/SM-A720F;FBSV/8.0.0;FBCA/armeabi-v7a:armeabi;FBDM/{density=3.0,width=1080,height=1920};FB_FW/1;]",
        'Content-Type': 'application/x-www-form-urlencoded',
        'Host': 'graph.facebook.com',
        'X-FB-Net-HNI': str(random.randint(10000, 99999)),
        'X-FB-SIM-HNI': str(random.randint(10000, 99999)),
        'X-FB-Connection-Type': 'MOBILE.LTE',
        'X-Tigon-Is-Retry': 'False',
        'x-fb-session-id': 'nid=jiZ+yNNBgbwC;pid=Main;tid=132;nc=1;fc=0;bc=0;cid=62f8ce9f74b12f84c123cc23437a4a32',
        'x-fb-device-group': str(random.randint(1000, 9999)),
        'X-FB-Friendly-Name': 'ViewerReactionsMutation',
        'X-FB-Request-Analytics-Tags': 'graphservice',
        'X-FB-HTTP-Engine': 'Liger',
        'X-FB-Client-IP': 'True',
        'X-FB-Connection-Bandwidth': str(random.randint(20000000, 30000000)),
        'X-FB-Server-Cluster': 'True',
        'x-fb-connection-token': '62f8ce9f74b12f84c123cc23437a4a32'
    }
    
    try:
        response = requests.post("https://b-graph.facebook.com/auth/login", 
                               headers=headers, data=data, allow_redirects=False, timeout=30)
        pos = response.json()
    except Exception as e:
        print(f"{red}NETWORK ERROR --> {user}: {e}{r}")
        return

    if "session_key" in pos:
        print(f"{GREEN}SUCCESSFULLY --> {user} EXTRACTED SUCCESSFULLY.{wh}")
        
        cookie = ';'.join(i['name'] + '=' + i['value'] for i in pos['session_cookies'])
        c_user_value = next((i['value'] for i in pos['session_cookies'] if i['name'] == 'c_user'), None)
        access_token = pos.get("access_token", "")
        
        if not c_user_value:
            print(f"{red}ERROR: Could not extract c_user value{r}")
            return
            
        os.makedirs('/sdcard/SHARE', exist_ok=True)
        
        file_prefix = "New-" if account_type == 'new' else ""
        
        if user_choice == 'page':
            page_tokens = get_page_tokens(access_token)
            
            if page_tokens:
                print(f"{GREEN}FOUND {len(page_tokens)} PAGES FOR {user}{wh}")
                with open(f'/sdcard/SHARE/{file_prefix}tokpid.txt', 'a') as f:
                    f.write(f'{c_user_value}\n')
                with open(f'/sdcard/SHARE/{file_prefix}tokp.txt', 'a') as f:
                    f.write(f'{access_token}\n')
                
                with open(f'/sdcard/SHARE/{file_prefix}page_tokens.txt', 'a') as f:
                    for page in page_tokens:
                        f.write(f"{page.get('id', '')}|{page.get('access_token', '')}|{page.get('name', 'Unknown')}\n")
            else:
                print(f"{YELLOW}NO PAGES FOUND FOR {user}, SAVING AS USER TOKEN{r}")
                with open(f'/sdcard/SHARE/{file_prefix}toka.txt', 'a') as f:
                    f.write(f'{access_token}\n')
                with open(f'/sdcard/SHARE/{file_prefix}tokaid.txt', 'a') as f:
                    f.write(f'{c_user_value}\n')
        else:
            with open(f'/sdcard/SHARE/{file_prefix}toka.txt', 'a') as f:
                f.write(f'{access_token}\n')
            with open(f'/sdcard/SHARE/{file_prefix}tokaid.txt', 'a') as f:
                f.write(f'{c_user_value}\n')
        
        with open(f'/sdcard/SHARE/{file_prefix}cok.txt', 'a') as f:
            f.write(f'{cookie}\n')
        with open(f'/sdcard/SHARE/{file_prefix}cokid.txt', 'a') as f:
            f.write(f'{c_user_value}\n')
            
    else:
        error_msg = pos.get('error', {}).get('message', 'Unknown error')
        print(f"{red}FAILED --> {user}: {error_msg}{r}")

def start_tool():
    clear()
    logo()
    linex()
    print(f"{WHITE}「01」MANUAL THROUGH INPUT")
    print(f"{WHITE}「02」MANUAL THROUGH FILE")
    print(f"{WHITE}「03」AUTOMATIC THROUGH OPTION")
    linex()
    
    try:
        me = input(f'{WHITE}「Choose」 : {r}').strip()
        if me == '1':
            Manual()
        elif me == '2':
            ManFile()
        elif me == '3':
            Auto()
        else:
            print(f'{red}INVALID OPTION.{r}')
    except KeyboardInterrupt:
        print(f"\n{red}PROCESS INTERRUPTED BY USER{r}")
    except Exception as e:
        print(f'{red}UNEXPECTED ERROR: {e}{r}')

def get_current_time() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def validate_facebook_url(url: str) -> bool:
    return any(domain in url for domain in ['facebook.com', 'fb.com', 'fb.watch'])

def get_ids_tokens(file_path: str) -> List[str]:
    try:
        with open(file_path, 'r') as file:
            lines = [line.strip() for line in file if line.strip()]
            valid_lines = [line for line in lines if not line.startswith('#') and line]
            
            if not valid_lines:
                print(f"{YELLOW}WARNING: No valid data found in {file_path}{RESET}")
            return valid_lines
            
    except FileNotFoundError:
        print(f"{RED}ERROR: File not found at path: {file_path}{RESET}")
        return []
    except Exception as e:
        print(f"{RED}ERROR reading file {file_path}: {str(e)}{RESET}")
        return []

def share_post(token: str, share_url: str, shared_count: List[int], 
               headers: dict, max_retries: int = 3) -> bool:
    for attempt in range(max_retries):
        try:
            response = requests.post(
                f'https://graph.facebook.com/me/feed?access_token={token}',
                json={
                    'link': share_url,
                    'privacy': {'value': 'SELF'},
                    'no_story': True,
                },
                headers=headers,
                timeout=30
            )

            if response.status_code == 200:
                post_id = response.json().get('id')
                shared_count[0] += 1
                print(f'{GREEN}✓ SUCCESSFULLY SHARED ({shared_count[0]}): {post_id or "No ID"}{RESET}')
                linex()
                return True
            else:
                error_message = response.json().get('error', {}).get('message', 'Unknown error')
                print(f'{YELLOW}Attempt {attempt + 1}/{max_retries} failed: {error_message}{RESET}')
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)
                continue

        except requests.exceptions.Timeout:
            print(f'{YELLOW}TIMEOUT on attempt {attempt + 1}/{max_retries}{RESET}')
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)
            continue
            
        except requests.exceptions.RequestException as error:
            error_message = str(error)
            print(f'{RED}✗ REQUEST ERROR (attempt {attempt + 1}): {error_message}{RESET}')
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)
            continue

    print(f'{RED}✗ FINAL FAILURE after {max_retries} attempts{RESET}')
    linex()
    return False

def format_time_duration(seconds: float) -> str:
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{int(minutes)} minutes and {seconds:.2f} seconds"
    else:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        seconds = seconds % 60
        return f"{int(hours)} hours, {int(minutes)} minutes, and {seconds:.2f} seconds"

def token_worker(token: str, share_url: str, shared_count: List[int], 
                share_count: int, user_agents: List[str],
                delay_range: Tuple[float, float] = (0.1, 0.2)) -> int:
    """Worker function for each token - returns number of successful shares"""
    local_shares = 0
    
    while shared_count[0] < share_count and local_shares < (share_count // len(user_agents) + 1):
        headers = {
            'authority': 'graph.facebook.com',
            'cache-control': 'max-age=0',
            'sec-ch-ua-mobile': '?0',
            'user-agent': random.choice(user_agents),
            'accept': 'application/json',
            'content-type': 'application/json'
        }
        
        success = share_post(token, share_url, shared_count, headers)
        if success:
            local_shares += 1
        
        if shared_count[0] < share_count:
            time.sleep(random.uniform(*delay_range))
    
    return local_shares

def optimized_threading_worker(tokens: List[str], share_url: str, shared_count: List[int],
                             share_count: int, user_agents: List[str],
                             max_workers: int = 10) -> None:
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_token = {
            executor.submit(token_worker, token, share_url, shared_count, share_count, user_agents): token 
            for token in tokens
        }
        
        for future in as_completed(future_to_token):
            try:
                shares_done = future.result()
                token = future_to_token[future]
                print(f"{BLUE}Token completed: {shares_done} shares{RESET}")
            except Exception as exc:
                print(f'{RED}Token generated an exception: {exc}{RESET}')

def spam_sharev2():
    clear()
    logo()
    linex()
    print("                   「CHOOSE ACCOUNTS」")
    linex()
    print(" 「01」OLD ACCOUNT")
    print(" 「02」NEW ACCOUNT")
    print(" 「03」BACK TO MENU")
    linex()
    
    c = input(f'{WHITE}「Choose」 : {RESET}').strip()
    
    if c == '1' or c == '01':
        token_file_path = '/sdcard/SHARE/toka.txt'
        user_id_file_path = '/sdcard/SHARE/tokaid.txt'
    elif c == '2' or c == '02':
        token_file_path = '/sdcard/SHARE/New-toka.txt'
        user_id_file_path = '/sdcard/SHARE/New-tokp.txt'
    elif c == '3' or c == '03' or c == '0':
      main()
    else:
        print(f"{RED}ERROR: Invalid choice{RESET}")
        return

    user_ids = get_ids_tokens(user_id_file_path)
    tokens = get_ids_tokens(token_file_path)

    if not tokens:
        print(f"{RED}ERROR: No valid access tokens found.{RESET}")
        return

    print(f"{BLUE}Loaded {len(tokens)} tokens and {len(user_ids)} user IDs{RESET}")

    share_url = input('ENTER THE FACEBOOK POST LINK: ').strip()
    
    if not validate_facebook_url(share_url):
        print(f"{YELLOW}WARNING: This doesn't look like a Facebook URL{RESET}")
        proceed = input("Do you want to continue? (y/n): ").lower()
        if proceed != 'y':
            return

    try:
        share_count = int(input('ENTER THE NUMBER OF SHARES: '))
        if share_count <= 0:
            print(f"{RED}ERROR: Share count must be positive{RESET}")
            return
    except ValueError:
        print(f"{RED}ERROR: Please enter a valid number{RESET}")
        return

    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1',
        'Mozilla/5.0 (Linux; Android 10; SM-A505FN) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36',
    ]

    shared_count = [0]
    start_time = time.time()

    print(f"\n{BLUE}Starting optimized sharing process...{RESET}")
    print(f"{BLUE}Target: {share_url}{RESET}")
    print(f"{BLUE}Desired shares: {share_count}{RESET}")
    print(f"{BLUE}Tokens available: {len(tokens)}{RESET}")
    print(f"{BLUE}Start time: {get_current_time()}{RESET}")
    linex()

    optimized_threading_worker(
        tokens=tokens,
        share_url=share_url,
        shared_count=shared_count,
        share_count=share_count,
        user_agents=user_agents,
        max_workers=min(15, len(tokens))
    )

    end_time = time.time()
    time_taken = end_time - start_time

    linex()
    print(f'             SHARING COMPLETE')
    linex()
    print(f'☯️  TOTAL SHARED POSTS: {GREEN}{shared_count[0]}{RESET}')
    print(f'🎯 TARGET SHARES: {share_count}')
    print(f'📊 SUCCESS RATE: {(shared_count[0]/share_count*100):.1f}%' if share_count > 0 else '📊 SUCCESS RATE: 0%')
    print(f'🔗 POST URL: {RESET}{share_url[:60]}...' if len(share_url) > 60 else f'🔗 POST URL: {RESET}{share_url}')
    print(f'🕛 START TIME: {get_current_time()}')
    print(f'🕛 END TIME: {get_current_time()}')
    print(f"⌛ TIME TAKEN: {format_time_duration(time_taken)}")
    
    shares_per_minute = (shared_count[0] / time_taken) * 60 if time_taken > 0 else 0
    print(f"📈 SHARES PER MINUTE: {shares_per_minute:.2f}")
    linex()

def remove_dead_accounts():
    clear()
    logo()
    linex()
    print(" 「01」OLD ACCOUNT")
    print(" 「02」NEW ACCOUNT")
    print(" 「00」BACK TO MENU")
    linex()
    
    choice6 = input(f'{WHITE}「Choose」 : {RESET}').strip()
    
    file_mapping = {
        '1': ('/sdcard/SHARE/toka.txt', '/sdcard/SHARE/tokaid.txt'),
        '01': ('/sdcard/SHARE/toka.txt', '/sdcard/SHARE/tokaid.txt'),
        '2': ('/sdcard/SHARE/New-tok.txt', '/sdcard/SHARE/New-tokp.txt'),
        '02': ('/sdcard/SHARE/New-tok.txt', '/sdcard/SHARE/New-tokp.txt')
    }
    
    if choice6 == '00' or choice6 == '0':
        main()
        return
    
    if choice6 not in file_mapping:
        print(f"{RED}Invalid choice!{RESET}")
        return
    
    token_file_path, user_id_file_path = file_mapping[choice6]  # Fixed variable name
    
    tokens = get_ids_tokens(token_file_path)
    user_ids = get_ids_tokens(user_id_file_path)
    
    if not tokens:
        print(f"{RED}No tokens found in the file!{RESET}")
        return
    
    # Ensure both lists have same length
    min_length = min(len(tokens), len(user_ids))
    tokens = tokens[:min_length]
    user_ids = user_ids[:min_length]
    
    linex()
    print(f"{BLUE}Checking for dead accounts...{RESET}")
    print(f"{BLUE}Total accounts: {len(tokens)}{RESET}")
    print(f"{BLUE}This may take a while depending on the number of accounts{RESET}")
    linex()
    
    valid_tokens = []
    valid_user_ids = []
    dead_count = 0
    checked_count = 0
    
    # Thread-safe counters
    lock = threading.Lock()
    
    def check_single_account(token_user_pair):
        token, user_id = token_user_pair
        is_valid = is_token_valid(token)
        
        with lock:
            nonlocal checked_count, dead_count
            checked_count += 1
            if not is_valid:
                dead_count += 1
        
        return token, user_id, is_valid
    
    # Use threading for faster checking
    max_workers = min(15, len(tokens))  # Optimal number of threads
    
    print(f"{BLUE}Using {max_workers} threads for faster checking...{RESET}")
    linex()
    
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Create pairs of tokens and user_ids
        token_user_pairs = list(zip(tokens, user_ids))
        
        # Submit all tasks
        future_to_account = {
            executor.submit(check_single_account, pair): pair 
            for pair in token_user_pairs
        }
        
        # Process results as they complete
        for future in as_completed(future_to_account):
            token, user_id, is_valid = future.result()
            
            if is_valid:
                valid_tokens.append(token)
                valid_user_ids.append(user_id)
                status = f"{GREEN}VALID{RESET}"
            else:
                status = f"{RED}DEAD{RESET}"
            
            # Display progress
            with lock:
                progress = f"Progress: {checked_count}/{len(tokens)} | Dead: {dead_count} | {status}"
                print(f"{progress}", end='\r')
    
    end_time = time.time()
    time_taken = end_time - start_time
    
    print("\n")  # Move to next line after progress
    linex()
    
    # Save results
    if dead_count > 0:
        try:
            with open(token_file_path, 'w') as file:
                file.write('\n'.join(valid_tokens) + '\n')
            
            with open(user_id_file_path, 'w') as file:
                file.write('\n'.join(valid_user_ids) + '\n')
            
            print(f"{GREEN}✓ Successfully removed {dead_count} dead accounts!{RESET}")
            print(f"{GREEN}✓ {len(valid_tokens)} valid accounts remaining{RESET}")
            print(f"{BLUE}✓ Files updated: {token_file_path}{RESET}")
            print(f"{BLUE}✓ Files updated: {user_id_file_path}{RESET}")
            
        except Exception as e:
            print(f"{RED}✗ Error saving files: {str(e)}{RESET}")
    else:
        print(f"{GREEN}✓ No dead accounts found!{RESET}")
        print(f"{GREEN}✓ All {len(tokens)} accounts are valid{RESET}")
    
    # Display statistics
    linex()
    print(f"{BLUE}📊 CHECKING STATISTICS{RESET}")
    print(f"🔍 Total checked: {len(tokens)}")
    print(f"💀 Dead accounts: {dead_count}")
    print(f"✅ Valid accounts: {len(valid_tokens)}")
    print(f"📈 Success rate: {(len(valid_tokens)/len(tokens)*100):.1f}%")
    print(f"⏱️  Time taken: {format_time_duration(time_taken)}")
    
    # Calculate speed
    accounts_per_second = len(tokens) / time_taken if time_taken > 0 else 0
    print(f"🚀 Speed: {accounts_per_second:.2f} accounts/second")
    linex()

def is_token_valid(token):
    """Check if a Facebook token is valid"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        response = requests.get(
            f'https://graph.facebook.com/me?fields=id,name&access_token={token}',
            headers=headers,
            timeout=15  # Increased timeout
        )
        
        if response.status_code == 200:
            data = response.json()
            return 'id' in data and 'name' in data
        else:
            return False
            
    except requests.exceptions.Timeout:
        return False
    except requests.exceptions.ConnectionError:
        return False
    except requests.exceptions.RequestException:
        return False
    except Exception:
        return False

# You'll also need these helper functions if not already defined:
def format_time_duration(seconds: float) -> str:
    """Format time duration in a human-readable way"""
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{int(minutes)} minutes and {seconds:.2f} seconds"
    else:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        seconds = seconds % 60
        return f"{int(hours)} hours, {int(minutes)} minutes, and {seconds:.2f} seconds"

main()