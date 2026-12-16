from fastapi import FastAPI
app=FastAPI(title='constellation25-os')
@app.get('/api/health')
def h(): return {'status':'ok','node':'constellation25-os'}
