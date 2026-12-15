from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import redis
import json
from datetime import timedelta
import requests
import socket


redis_db = redis.StrictRedis(host=os.environ.get("REDIS_DOMAIN","redis"),port=6379,decode_responses=True)
class MyRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        redis_db.incr('count')
        city_name = self.path.split('?')[1].split('=')[1] if '?' in self.path else 'Unknown'
        cached_data = redis_db.get(city_name)
        if cached_data:
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(json.loads(cached_data)).encode())
        else:
            url = "https://weather-by-api-ninjas.p.rapidapi.com/v1/weather"
            querystring = {"city": city_name}

            headers = {
                "X-RapidAPI-Key": os.environ.get("API_KEY", "REDACTED_COURSEWORK_SECRET"),
                "X-RapidAPI-Host": "weather-by-api-ninjas.p.rapidapi.com"
            }

            response = requests.get(url, headers=headers, params=querystring).json()
            city_data = {'pod': socket.gethostname() ,'name':city_name,'min': response['min_temp'] , 'max': response['max_temp']}
            redis_db.setex(city_name,time=timedelta(minutes=int(os.environ.get("EXPIRATION",'5'))),value=json.dumps(city_data))
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(city_data).encode())




def run(server_class=HTTPServer, handler_class=MyRequestHandler, port=int(os.environ.get('PORT', '8080'))):
    server_address = ('', int(os.environ.get("PORT",'8080')))
    httpd = server_class(server_address, handler_class)
    print(f'Starting server on port {port}...')
    httpd.serve_forever()


if __name__ == '__main__':
    run()