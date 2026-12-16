from contextlib import contextmanager
import os
from pathlib import Path
from typing import Iterator


@contextmanager
def single_instance_lock(lock_path: Path) -> Iterator[None]:
    """Acquire an exclusive lockfile or raise RuntimeError if already running."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError as exc:
        raise RuntimeError(f"Another instance holds {lock_path.name}") from exc

    try:
        os.write(fd, str(os.getpid()).encode("ascii"))
        os.close(fd)
        yield
    finally:
        lock_path.unlink(missing_ok=True)


if __name__ == "__main__":
    lock = Path("./sandbox_pricewatch.lock")
    with single_instance_lock(lock):
        print("Lock acquired! Exists during run:", lock.exists())
    print("Lock released! Exists after run:", lock.exists())
