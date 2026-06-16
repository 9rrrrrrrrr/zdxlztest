import hashlib
def encryt_sha224(data):
    sh = hashlib.sha224()
    sh.update(data.encode('utf-8'))
    return sh.hexdigest()

def encryt_sha256(data):
    sh = hashlib.sha256()
    sh.update(data.encode('utf-8'))
    return sh.hexdigest()

def encryt_sha384(data):
    sh = hashlib.sha384()
    sh.update(data.encode('utf-8'))
    return sh.hexdigest()

def encryt_sha512(data):
    sh = hashlib.sha512()
    sh.update(data.encode('utf-8'))
    return sh.hexdigest()