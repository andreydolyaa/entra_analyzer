import sys
import argparse
import json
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

    # users = graph_client.get_all_users()
    # print(json.dumps(users, indent=2))
    # user = graph_client.get_user("albert.einstein@pwn2.cloud")
    # user = graph_client.get_user("b63f4951-7c44-4d98-9e65-ca67e6d12453")
    # print(json.dumps(user, indent=2))
    # user_logins = graph_client.get_user_signings("b63f4951-7c44-4d98-9e65-ca67e6d12453")
    # print(json.dumps(user_logins, indent=2))
    directory_audits =  graph_client.get_directory_audits()
    print(json.dumps(directory_audits, indent=2))


if __name__ == "__main__":
    main()
