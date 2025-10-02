import requests
# https://rapidapi.com/diyorbekkanal/api/instagram-post-reels-stories-downloader-api/playground/apiendpoint_a74a3eed-ef82-492a-bd4f-b06399c4c789


def instagram_downloader(link):
    url = "https://instagram-post-reels-stories-downloader-api.p.rapidapi.com/instagram/"

    querystring = {"url":link}

    headers = {
        "x-rapidapi-key": "36c3d60e6fmsh4f7f434105c8bf9p159e39jsne675945228a7",
        "x-rapidapi-host": "instagram-post-reels-stories-downloader-api.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring)
    data = response.json()
    return data


# print(instagram_downloader(link="https://www.instagram.com/p/DL4ltdGoXXq/"))

# one photo
# print(data['result'][0]['url'])
# list photo
# for d in data['result']:
#     print(d['url'])

# video
# print(data['result'][0]['url'])
