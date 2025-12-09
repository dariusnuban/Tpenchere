from itertools import count
from utils import Cli
from auction import Auction


class BlindAuction(Auction):

    def play(self):
        self.cli.display('Started auction of type: Blind')
        opening_bid = self.input_opening_bid()
        bidders = self.input_bidders()

        standing_bid = opening_bid
        winner = None

        for bidder in bidders:
            bid = self.cli.prompt(
                f"Opening bid is {opening_bid}. {bidder} bids:"
            )
            bid = int(bid)
            if bid > standing_bid:
                standing_bid = bid
                winner = bidder
        self.display_winner(winner, standing_bid)


if __name__ == "__main__":
    auction = BlindAuction()
    auction.play()
