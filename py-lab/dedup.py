def deduplicate(data):

    latest={}
    if not data:
        return []
    for i in data:
        key = (i["subject_id"],i["test_name"],i["visit_date"]) 
        if key not in latest or i["load_ts"] > latest[key]["load_ts"] :
            latest[key]= i
    return list(latest.values())

     