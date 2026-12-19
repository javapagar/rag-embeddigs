import datetime
import os


class MetadataGetter:
    @staticmethod
    def get(path: str) -> list[dict[str, str]]:
        files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]

        metadata = []
        for file in files:
            dict = {
                "source": os.path.join(path, file),
                "category": file.replace(".txt", ""),
                "created_at": str(datetime.datetime.now().date()),
            }
            metadata.append(dict)

        return metadata
