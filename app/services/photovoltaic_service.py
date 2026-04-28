class PhotovoltaicService:

    def get_status(self, location: str):
        return {
            "location": location,
            "voltaje": 48.2,
            "estado": "NORMAL"
        }