import requests
import logging

class Notifier:
    def __init__(self, ntfy_topic="career_assistant_alerts"):
        self.ntfy_url = f"https://ntfy.sh/{ntfy_topic}"
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)

    def send_notification(self, message: str, tags: list = None):
        """
        Sends a notification to the specified ntfy.sh topic.
        The user can install the ntfy app on their mobile to receive these.
        """
        try:
            self.logger.info(f"Sending notification: {message}")
            headers = {}
            if tags:
                headers["Tags"] = ",".join(tags)
            
            response = requests.post(
                self.ntfy_url,
                data=message.encode('utf-8'),
                headers=headers
            )
            if response.status_code == 200:
                self.logger.info("Notification sent successfully via ntfy.sh")
            else:
                self.logger.error(f"Failed to send notification: {response.text}")
        except Exception as e:
            self.logger.error(f"Error sending notification: {e}")

# Singleton instance
notifier = Notifier()
