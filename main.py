from fastapi import FastAPI, HTTPException
import psycopg2
import pandas as pd

# create FastAPI object
app = FastAPI()


def getConnection():
    # create connection
    conn = psycopg2.connect(
        dbname="neondb", user="neondb_owner", password="npg_sLfVg8iW4EwO",
        host="ep-steep-water-a102fmjl-pooler.ap-southeast-1.aws.neon.tech",
    )

    return conn

# endpoint (pintu) - get welcome message
@app.get('/')
async def getWelcome(): #handler
    return {
        "msg": "sample-fastapi-pg"
    }


# endpoint untuk get data profiles (dari db)
@app.get('/profiles')
async def getProfiles(): #handler
    #connect
    connection = getConnection()

    # read sql (via pandas)
    df = pd.read_sql("select * from profiles", connection)

    # response
    return df.to_dict(orient="records")



# endpoint untuk get data profiles by id
@app.get('/profiles/{id}') #path/url parameter
async def getProfileById(id: int):
    #connect
    connection = getConnection()

    # read sql (via pandas)
    df = pd.read_sql(f'''
        select * 
        from profiles
        -- filter untuk id
        where id = {id}
''', connection)

#check if data not exits

    if len(df) > 0:
        # success -> response
        return df.to_dict(orient="records")
    else:
        #error
        raise HTTPException(status_code=404, detail="Data Tidak ditemukan")

# @app.post(...)
# async def createProfile():
#     pass


# @app.patch(...)
# async def updateProfile():
#     pass


# @app.delete(...)
# async def deleteProfile():
#     pass
