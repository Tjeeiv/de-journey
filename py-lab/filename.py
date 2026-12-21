import re
from datetime import datetime 

def parse_lab_filename( name):
 
    pattern = r"^labs_([A-Za-z0-9]+)_([A-Za-z0-9]+)_(\d{8})(?:_v(\d+))?\.csv$"

    match = re.match(pattern , name)
     
    if not match:
        raise ValueError("Invalid Filename")

    study, site, date_str, version_str = match.groups()

    try: 
        file_date = datetime.strptime(date_str, "%Y%m%d").date()
    except ValueError:
        raise ValueError("Invaild Date")

    version = int(version_str)if version_str else 1 

    return {
        "study": study,
        "site": site,
        "file_date": file_date,
        "version": version
    }
