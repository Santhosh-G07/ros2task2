#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from example_interfaces.srv import AddTwoInts


class VendingServer(Node):

    def __init__(self):
        super().__init__('vending_server')

        self.srv = self.create_service(
            AddTwoInts,
            'buy_item',
            self.callback
        )

        self.menu = {
            1: ("chips", 20),
            2: ("cola", 35),
            3: ("juice", 25),
            4: ("cookies", 15)
        }

        self.get_logger().info("Vending Machine Started")

    def callback(self, request, response):

        item_id = request.a
        amount = request.b

        if item_id not in self.menu:
            response.sum = -999
            return response

        item_name, price = self.menu[item_id]

        if amount == price:
            print(f"Thanks for purchasing {item_name}")
            response.sum = 0

        elif amount > price:
            change = amount - price
            print(f"Thanks for purchasing {item_name}")
            print(f"Change: {change}")
            response.sum = change

        else:
            remaining = price - amount
            print(f"Need {remaining} more for {item_name}")
            response.sum = -remaining

        return response


def main(args=None):

    rclpy.init(args=args)

    node = VendingServer()

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == '__main__':
    main()
