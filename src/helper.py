import base64
import os
import pandas as pd
import io


def parse_content(content:str, filename:str) -> dict:
    
    # Split in type and string
    content_type, content_string = content.split(",")
    decoded = base64.b64decode(content_string)

    name, ext = os.path.splitext(filename)

    try:
        if "csv" in ext:
            # Assumes upload is *.csv
            df = pd.read_csv(
                io.StringIO(decoded.decode("utf-8")),
                sep=",",
            )
            return df.to_dict("list")
        
        elif "txt" in ext:
            df = pd.read_csv(
                io.StringIO(decoded.decode("utf-8")),
                sep="\t",
            )
            return df.to_dict("list")
        
        elif "xls" in ext:
            # Assumes *.xls or *.xlsx
            df = pd.read_excel(
                io.BytesIO(decoded)
            )
            return df.to_dict("list")
        

    except Exception as e:
        print(e)
        return None

