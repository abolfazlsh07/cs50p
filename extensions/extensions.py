MIME_TYPES = {
    ".gif": "image/gif",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".pdf": "application/pdf",
    ".txt": "text/plain",
    ".zip": "application/zip",
}


def mime_type(filename):
    extension = filename.strip().lower().rsplit(".", 1)
    # Unknown or missing extensions use the generic binary MIME type.
    if len(extension) == 2:
        return MIME_TYPES.get(f".{extension[1]}", "application/octet-stream")
    return "application/octet-stream"


def main():
    print(mime_type(input("File name: ")))


if __name__ == "__main__":
    main()