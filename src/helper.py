import base64
import os
import pandas as pd
import io


def parse_content(content:str, filename:str):
    
    # Split in type and string
    content_type, content_string = content.split(",")
    decoded = base64.b64decode(content_string)

    name, ext = os.path.splitext(filename)

    try:
        if "csv" in ext:
            # Assumes upload is *.csv
            df = pd.read_csv(
                io.StringIO(decoded.decode("utf-8"))
            )
        
        elif "txt" in ext:
            df = pd.read_csv(
                io.StringIO(decoded.decode("utf-8")),
                sep="\t",
            )
        
        elif "xls" in ext:
            # Assumes *.xls or *.xlsx
            df = pd.read_excel(
                io.BytesIO(decoded)
            )

    except Exception as e:
        print(e)
        return None

