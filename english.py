from itertools import count
from utils import Cli
from auction import Auction
class EnglishAuction(Auction):

    def play(self):
        self.cli.display('Started auction of type: English')

        opening_bid = self.input_opening_bid()
        bidders = self.input_bidders()

        standing_bid = opening_bid
        winner = None
        L = [1]

        while L != []:
            L = []
            for bidder in bidders:
                bid = self.cli.prompt(
                    f"Standing bid is {standing_bid}. {bidder} bids:"
                )

                if not bid:
                    continue

                L.append(bid)

                bid = int(bid)
                if bid > standing_bid:
                    standing_bid = bid
                    winner = bidder
        self.display_winner(winner, standing_bid)


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()