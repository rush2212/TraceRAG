import unittest
from dataclasses import dataclass
from unittest.mock import Mock

from frontend.upload_batch import upload_batch


@dataclass
class SelectedPDF:
    name: str
    contents: bytes = b"sample PDF"
    type: str = "application/pdf"

    def getvalue(self):
        return self.contents


class UploadBatchTest(unittest.TestCase):
    def test_batch_sends_each_file_and_records_results(self):
        history = {}
        send = Mock(return_value="Ready")
        results = list(upload_batch(
            [SelectedPDF("a.pdf"), SelectedPDF("b.pdf")], history, send
        ))
        self.assertEqual(send.call_count, 2)
        self.assertEqual(len(history), 2)
        self.assertTrue(all(result.indexed for result in results))
        self.assertEqual(results[0].size_bytes, len(b"sample PDF"))
        send.assert_any_call("a.pdf", b"sample PDF", "application/pdf")

    def test_reselection_and_duplicates_do_not_resend_successful_files(self):
        history = {}
        send = Mock(return_value="Ready")
        file = SelectedPDF("a.pdf")
        list(upload_batch([file, file], history, send))
        list(upload_batch([file], history, send))
        send.assert_called_once()

    def test_revised_content_with_same_filename_is_uploaded(self):
        history = {}
        send = Mock(return_value="Ready")
        list(upload_batch([SelectedPDF("a.pdf", b"original")], history, send))
        list(upload_batch([SelectedPDF("a.pdf", b"revised")], history, send))
        self.assertEqual(send.call_count, 2)
        self.assertEqual(len(history), 2)

    def test_failure_does_not_stop_batch_and_only_failed_file_is_retried(self):
        history = {}
        files = [SelectedPDF("a.pdf"), SelectedPDF("b.pdf")]
        send = Mock(side_effect=[TimeoutError("Timed out"), "Ready", "Retried"])
        first = list(upload_batch(files, history, send))
        self.assertFalse(first[0].indexed)
        self.assertEqual(first[0].message, "Timed out")
        self.assertTrue(first[1].indexed)

        retry = list(upload_batch(files, history, send))
        self.assertTrue(all(result.indexed for result in retry))
        self.assertEqual(send.call_count, 3)
        self.assertEqual(len(history), 2)
        self.assertTrue(all(result.indexed for result in history.values()))

    def test_empty_selection_does_not_send_requests(self):
        send = Mock()
        self.assertEqual(list(upload_batch([], {}, send)), [])
        send.assert_not_called()


if __name__ == "__main__":
    unittest.main()
