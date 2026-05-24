#!/usr/bin/env python3

import sys

import rclpy
from rclpy.node import Node

from example_interfaces.srv import AddTwoInts


class VendingClient(Node):

    def __init__(self):
        super().__init__('vending_client')

        self.client = self.create_client(
            AddTwoInts,
            'buy_item'
        )

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')

    def send_request(self, item, amount):

        request = AddTwoInts.Request()

        request.a = item
        request.b = amount

        self.future = self.client.call_async(request)

        rclpy.spin_until_future_complete(self, self.future)

        return self.future.result()


def main(args=None):

    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print("Usage:")
        print("ros2 run vending_machine client <item_id> <amount>")
        return

    item = int(sys.argv[1])
    amount = int(sys.argv[2])

    client = VendingClient()

    response = client.send_request(item, amount)

    print("Response:", response.sum)

    rclpy.shutdown()


if __name__ == '__main__':
    main()
