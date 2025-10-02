# import requests
#
# def yt_downloader(link):
#     url = "https://youtube138.p.rapidapi.com/auto-complete/"
#
#     querystring = {"q": "desp", "hl": "en", "gl": "US"}
#
#     headers = {
#         "x-rapidapi-key": "36c3d60e6fmsh4f7f434105c8bf9p159e39jsne675945228a7",
#         "x-rapidapi-host": "youtube138.p.rapidapi.com"
#     }
#
#     response = requests.get(url, headers=headers, params=querystring)
#     data = response.json()
#     return data

import requests

def yt_downloader(link):
    url = "https://youtube-media-downloader.p.rapidapi.com/v2/playlist/videos"

    querystring = {"playlistId":"PLeCdlPO-XhWFzEVynMsmosfdRsIZXhZi0"}

    headers = {
	"x-rapidapi-key": "36c3d60e6fmsh4f7f434105c8bf9p159e39jsne675945228a7",
	"x-rapidapi-host": "youtube-media-downloader.p.rapidapi.com"
    }
    response = requests.get(url, headers=headers, params=querystring)
    data = response.json()
    return data
