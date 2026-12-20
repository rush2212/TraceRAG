"""Session-local upload tracking, independent of Streamlit and HTTP clients."""

from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class UploadResult:
    filename: str
    size_bytes: int
    indexed: bool
    message: str


def upload_batch(files, history, send_file):
    """Yield one result per selection, retrying only files without prior success.

    ``send_file(name, contents, content_type)`` returns a success message or
    raises an exception. History holds metadata only, never the PDF contents.
    """
    for file in files:
        contents = file.getvalue()
        identity = (file.name, sha256(contents).hexdigest())
        previous = history.get(identity)
        if previous is not None and previous.indexed:
            yield previous
            continue

        try:
            message = send_file(file.name, contents, file.type)
        except Exception as exc:
            result = UploadResult(file.name, len(contents), False, str(exc))
        else:
            result = UploadResult(file.name, len(contents), True, message)
        history[identity] = result
        yield result
