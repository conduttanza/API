import requests

# Source - https://stackoverflow.com/a/3682808
# Posted by Michał Niklas, modified by community. See post 'Timeline' for change history
# Retrieved 2026-03-24, License - CC BY-SA 4.0
from datetime import datetime
# if you encounter a "year is out of range" error the timestamp
# may be in milliseconds, try `ts /= 1000` in that case


def get_ISS():
    # Define the API endpoint URL
    url = 'http://api.open-notify.org/iss-now.json'

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            posts = response.json()
            return posts
        else:
            print('Error:', response.status_code)
            return None
    except KeyboardInterrupt:
        pass

def get_people():
    # Define the API endpoint URL
    url = 'http://api.open-notify.org/astros.json'

    try:
        # Make a GET request to the API endpoint using requests.get()
        response = requests.get(url)

        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            posts = response.json()
            return posts
        else:
            print('Error:', response.status_code)
            return None
    except KeyboardInterrupt:
        pass

def main():

    ISS = get_ISS()
    if ISS:
        posDict = ISS['iss_position']
        
        timeStmp = ISS['timestamp']
        
        print('date: ', datetime.utcfromtimestamp(timeStmp).strftime('%Y-%m-%d %H:%M:%S'))
        
        lat = posDict['latitude']
        lon = posDict['longitude']
        
        print(f'ISS lat: {lat}')
        print(f'ISS lon: {lon}')
    else:
        print('Failed to fetch ISS from API.')
    
    people = get_people()
    if people:
        peopleNum = people['number']
        print(f'there are {peopleNum} people in space rn')
        i = 0
        for p in people['people']:
            i+=1
            person = p['name']
            pCraft = p['craft']
            print(f'{i}. {person} is in the {pCraft}')
    else:
        print('Failed to fetch ISS from API.')

if __name__ == '__main__':
    main()