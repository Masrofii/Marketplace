import cloudinary.uploader

def upload_image(file):
    """Upload image to Cloudinary, return hosting URL or Nothing *_*"""
    if not file or file.filename == '':
        return None
    try:
        result = cloudinary.uploader.upload(
            file,
            folder="marketplace",
            transformation=[{"width": 800, "crop": "limit"}]
        )
        return result.get("secure_url")
    except Exception as e:
        print(f":( Cloudinary upload error: {e} :(")
        return None
