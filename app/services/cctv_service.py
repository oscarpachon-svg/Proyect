class CCTVService:

    def view_camera(self, camera_id: str):
        if camera_id == "offline":
            return {"estado": "OFFLINE"}
        return {"estado": "ONLINE", "stream": "rtsp://camera"}

    def get_events(self):
        return [
            {"evento": "Movimiento", "criticidad": "MEDIA"},
            {"evento": "Pérdida de señal", "criticidad": "ALTA"}
        ]