from telethon.sync import TelegramClient
from telethon.tl.functions.channels import GetParticipantsRequest, ApproveChannelJoinRequests
from telethon.tl.types import ChannelParticipantsRecent

# Replace with your actual credentials
api_id = 20146543
api_hash = '565b1bf38a8e81174f58a1b6111d7f0e'
channel_username = '-1002644587444'  # Can be @channel or ID

# Create a new Telegram client session
client = TelegramClient('session_name', api_id, api_hash)

async def approve_all_join_requests():
    await client.start()

    try:
        # Get join requests
        join_requests = await client.get_participants(
            channel_username,
            filter=ChannelParticipantsRecent(),
            aggressive=True
        )

        users_to_approve = [user.id for user in join_requests]

        if users_to_approve:
            await client(ApproveChannelJoinRequests(channel=channel_username, users=users_to_approve))
            print(f"Approved {len(users_to_approve)} join requests.")
        else:
            print("No pending join requests.")

    except Exception as e:
        print(f"Error: {e}")

    await client.disconnect()

client.loop.run_until_complete(approve_all_join_requests())
