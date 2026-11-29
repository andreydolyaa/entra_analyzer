import sys
import argparse
from graph_client import GraphClient, AuthError


def main():
    # parser = argparse.ArgumentParser(description="Entra account compromise investigator")
    # parser.add_argument("user", help="User principal name, e.g. bob@contoso.com")
    # parser.add_argument("--days", type=int, default=7, help="Lookback window in days")
    # args = parser.parse_args()

    # print(f"Investigating {args.user} over the last {args.days} days")
    graph_client = GraphClient()
    try:
        graph_client.get_access_token()
    except AuthError as e:
        print(f"Auth Failed! {e}")
        sys.exit(1)

    graph_client.get_all_users()


if __name__ == "__main__":
    main()
