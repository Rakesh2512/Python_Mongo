#!/bin/bash


#Access Arguement
export uri=$1
export database=$2
export Collection=$3
export BatchSizeValue=$4
export BatchId=$5

#python a.py

python aaacontct.py "$uri" "$database" "$Collection" "$BatchSizeValue" "$BatchId"

#APP_NAME="rakesh:app" uri 
#HOST="0.0.0.0"
#PORT="8080"

#echo "Starting server---------------->"
#echo "Starting FastAPI app: $APP_NAME"
#echo "Open in browser: http://$HOST:$PORT"
#uvicorn "$APP_NAME" --host "$HOST" --port "$PORT" --reload
#uvicorn api:app --host 0.0.0.0 --port 8080 --reload
