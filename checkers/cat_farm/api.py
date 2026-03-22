import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def requests_with_retries(
    retries=3,
    backoff_factor=0.3,
    status_forcelist=(400, 404, 500, 502),
    session=None,
):
    session = session or requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    return session


class Api:
    def __init__(self, host):
        self.host = host

    def get_cat_name(self, cat_id):
        return requests_with_retries().get(f"http://{self.host}:8888/cat/{cat_id}").headers["Name"]

    def add_cat(self, cat_id, cat_name, x, y):
        res = requests_with_retries().post(f"http://{self.host}:8888/cat/{cat_id}", headers={
            "Name": cat_name,
            "x": str(x),
            "y": str(y)
        })
        res.raise_for_status()

    def meow_meow(self, x, y):
        res = requests_with_retries().get(f"http://{self.host}:8888/meow-meow", headers={
            "x": str(x),
            "y": str(y)
        })

        return res.text.split(",")

    def get_farm(self, farm_id):
        res = requests_with_retries().get(f"http://{self.host}:8888/farm/", headers={
            "FarmId": farm_id
        })
        return res.text

    def create_farm(self, farm_id, farm_name, *cats):
        res = requests_with_retries().post(f"http://{self.host}:8888/farm/{farm_id}", headers={
            "Name": farm_name,
            "Cats": ",".join(cats)
        })
        res.raise_for_status()
