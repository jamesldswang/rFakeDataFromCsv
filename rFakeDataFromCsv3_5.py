import csv
import json
import requests
import random
import threading
from pynput import keyboard

# Initialize dataPointArray and deltaTime
dataPointArray = []
deltaTime = 0
Reversion="3.5.1"
column_index=0
# Set when the user presses Q to end the program
exit_event = threading.Event()

# Seconds to wait for the server before giving up on one request
REQUEST_TIMEOUT = 10

# Initialize counter
counter = 0  # 新增一個計數器變數

# Initialize IP address from config.csv
ip_address = "192.168.1.10"  # Default value


def read_ip_from_config(file_path='config.csv'):
    global ip_address
    global ip_port
    global NoRandom #=1 Don't use random data, use column shift to get data
    global Token
    with open(file_path, mode='r', encoding='utf-8-sig') as file:
        reader = csv.reader(file)
        ip_address = next(reader)[0]  # A column first row for IP address
        ip_port =  next(reader)[0] # B column
        NoRandom =  next(reader)[0] # C column
        Token =  next(reader)[0] #  column
        print("rFakeDataFromCsv Reversion: ",Reversion)
        print("ip_address:", ip_address)
        print("NoRandom:",NoRandom)
# Read from CSV and populate dataPointArray


def init_from_csv(file_path):
    global deltaTime
    with open(file_path, mode='r', encoding='utf-8-sig') as file:
        reader = csv.reader(file)
        deltaTime = float(next(reader)[0])  # A column first row for deltaTime
        
        # 读取第2 row数据 (因第1 row是放deltaTime)   
        second_row = next(reader)
        print("reader:",reader)
        #print("second_row:",second_row)
        # 确定columns数
        global max_columns
        max_columns = len(second_row)-2 #-2 是因為column 0是mark, column 1是uid. max_columns是給NoRandom 時切換column時參考
        print("max_columns:",max_columns)

        for row in reader:
            dataPoint = {}
            dataPoint['uid'] = row[1]  # B column
            dataPoint['value'] = row[2:]  # C column and onwards
            dataPointArray.append(dataPoint)

# Convert dataPointArray to JSON


def convert_to_json(ColumCount):
    global NoRandom
    jsonArray = []
    for dataPoint in dataPointArray:
        json_obj = {}
        json_obj['uid'] = dataPoint['uid']
        # Choose a random value from value array
        #print("NoRandom2:",NoRandom)
        if  NoRandom=='1': #Since read in CSV is a string not an int. 
            json_obj['value'] =dataPoint['value'][ColumCount]
            #print("ColumCount1:",ColumCount)
        else:
            json_obj['value'] = random.choice(dataPoint['value'])
            #print("ColumCount2:",ColumCount,NoRandom)
        jsonArray.append(json_obj)
    return json.dumps(jsonArray, indent=4)

# Call API with the JSON data


def call_api_with_single_uid():
    # Use the global ip_address here
    # ip_port may be "9330", "9330/" or "5443/node-object/"
    url = f"{ip_address.strip().rstrip('/')}:{ip_port.strip().strip('/')}/api/object/insert_value_by_uid/"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {Token}"
    }
    global column_index
    global max_columns
    data = convert_to_json(column_index)
    print("column_index:",column_index)
    column_index+=1
    if column_index==max_columns:
        column_index=0
    print("url", url)
    print("Data Point Array in JSON:")
    print(data)
    try:
        response = requests.put(url, headers=headers, json=json.loads(data), verify=False, timeout=REQUEST_TIMEOUT)
    except requests.exceptions.RequestException as e:
        # Keep running; the next loop will try again
        print("API request failed:", e)
        return
    print("API status:", response.status_code)
    try:
        print("API response:", response.json())
    except ValueError:
        print("API response (not JSON):", response.text[:500])


# Monitor for 'Q' key press to break the loop
def on_press(key):
    if getattr(key, 'char', None) in ('q', 'Q'):  # 檢查 "Q" 鍵 (大小寫皆可)
        exit_event.set()


# Main function
# Main function
if __name__ == '__main__':
    read_ip_from_config()  # Read IP from config.csv
    init_from_csv('FD.csv')

    with keyboard.Listener(on_press=on_press) as listener:
        while not exit_event.is_set():
            call_api_with_single_uid()
            counter += 1  # 將計數器加一
            print(f"Loop executed {counter} times.")  # 輸出計數器的值

            exit_event.wait(deltaTime)  # Wait for deltaTime seconds, or until Q is pressed

    # 結束程式並回到作業系統
    exit()

