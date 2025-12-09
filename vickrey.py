from itertools import count
from utils import Cli
from auction import Auction

class VickreyAuction(Auction):

    def play(self):
        self.cli.display('Started auction of type: Vickrey')
        opening_bid = self.input_opening_bid()
        bidders = self.input_bidders()

        standing_bid = opening_bid
        winner = None
        price= opening_bid

        for bidder in bidders:
            bid = self.cli.prompt(
                f"Opening bid is {opening_bid}. {bidder} bids:"
            )
            bid = int(bid)
            if bid > standing_bid:
                price=standing_bid
                standing_bid = bid
                winner = bidder
        self.display_winner(winner, price)


if __name__ == "__main__":
    auction = VickreyAuction()
    auction.play()from itertools import count
from utils import Cli
from auction import Auction

class VickreyAuction(Auction):

    def play(self):
        self.cli.display('Started auction of type: Vickrey')
        opening_bid = self.input_opening_bid()
        bidders = self.input_bidders()

        standing_bid = opening_bid
        winner = None
        price= opening_bid

        for bidder in bidders:
            bid = self.cli.prompt(
                f"Opening bid is {opening_bid}. {bidder} bids:"
            )
            bid = int(bid)
            if bid > standing_bid:
                standing_bid = bid
                winner = bidder
            if price < bid and bid != standing_bid:
                price=bid

        self.display_winner(winner, price)


if __name__ == "__main__":
    auction = VickreyAuction()
    auction.play()
