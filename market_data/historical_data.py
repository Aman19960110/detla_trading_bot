import requests
import json
from config.config import Config
from datetime import datetime, timedelta,timezone
import time
import pandas as pd
import logging
from logger.log_client import get_logger



logger = logging.getLogger('historical_data')


config = Config()




def get_historical_data(symbol,resolution):
    
    # Get current time (UTC)
    end_time = int(time.time())

    
    start_time = end_time - (24 * 60 * 60)

    headers = {
        'Accept': 'application/json'
    }

    r = requests.get(
        'https://api.india.delta.exchange/v2/history/candles',
        params={
            'resolution': resolution,
            'symbol': symbol,
            'start': start_time,
            'end': end_time
        },
        headers=headers
    )

    data = pd.DataFrame(r.json()['result'])
    data['time'] = pd.to_datetime(data['time'],unit='s',utc=True)
    data.drop(0,inplace=True)
    data = data[::-1].reset_index(drop=True)
    logger.debug(f'{data.tail()}')
    return data
