import asyncio
import raftos
import os

node_name = os.getenv("HOSTNAME")

async def main():
    cluster = [
        'node1:8000',
        'node2:8000',
        'node3:8000',
        'node4:8000',
        'node5:8000'
    ]

    address = f"{node_name}:8000"

    print(f"Starting node: {address}")

    try:
        await raftos.register(address, cluster=cluster)
    except Exception as e:
        print("Init error:", e)

    while True:
        try:
            leader = raftos.get_leader()

            if leader is None:
                print(f"[Node {node_name}] No leader elected yet")

            elif leader == address:
                print(f"[LEADER {node_name}] I am the leader")

            else:
                print(f"[FOLLOWER {node_name}] Current leader: {leader}")

        except Exception:
            # When quorum breaks → clean output
            print(f"[Node {node_name}] No leader elected yet")

        await asyncio.sleep(3)

asyncio.run(main())