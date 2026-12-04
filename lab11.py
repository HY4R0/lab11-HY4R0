# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    #   Create one coroutine for each number; each coroutine doubles its number.
    #   Run all coroutines concurrently with asyncio.gather and return their results.
    async def double(number):
        return number * 2

    return list(await asyncio.gather(*(double(number) for number in numbers)))


async def fastest(jobs):
    # Outline:
    #   Create a coroutine for each labeled delay that sleeps, then returns its label.
    #   Start all coroutines and inspect them in completion order; return the first label.
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    coroutines = [run_job(label, delay) for label, delay in jobs]
    for completed in asyncio.as_completed(coroutines):
        return await completed
    return None


def echo_once(host, port, message):
    # Outline:
    #   Open a TCP socket, connect to the host and port, send encoded text,
    #   receive the response, decode it, and return it as a string.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        client.sendall(message.encode())
        data = client.recv(1024)
        return data.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
