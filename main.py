from profiles import PROFILES
from ranker import load_crops, recommend


def main():
    crops = load_crops()
    print(f"Loaded crops: {len(crops)}")
    for name, profile in PROFILES.items():
        print(f"\n{name}")
        for crop, score, reasons in recommend(profile, crops):
            print(f"  {score:4.1f}  {crop['name']:22} {', '.join(reasons) or 'no strong reason'}")


if __name__ == "__main__":
    main()
