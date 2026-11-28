def main():
    print("=" * 50)
    print("DATA ANALYSIS RUNNING IN KUBERNETES")
    print("=" * 50)
    
    # Sample dataset
    data = [23, 45, 12, 67, 34, 89, 56, 78, 91, 43]
    
    print(f"\nDataset: {data}")
    print(f"Count: {len(data)}")
    print(f"Min: {min(data)}, Max: {max(data)}")


if __name__ == "__main__":
    main()