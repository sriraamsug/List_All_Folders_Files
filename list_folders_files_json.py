import os
import json

def list_all_items(root_dir):
    result = {}
    try:
        for item in os.listdir(root_dir):
            item_path = os.path.join(root_dir, item)
            try:
                if os.path.isdir(item_path):
                    result[item] = list_all_items(item_path)
                else:
                    result[item] = "file"
            except PermissionError:
                result[item] = "Permission denied (protected folder)"
    except PermissionError:
        return "Permission denied (protected folder)"
    return result

if __name__ == "__main__":
    root_directory = input("Enter the root directory path (e.g., D:\\): ").strip()
    structure = list_all_items(root_directory)

    # Save the structure to a JSON file
    output_json = "directory_structure.json"
    with open(output_json, 'w') as f:
        json.dump(structure, f, indent=4)

    print(f"Directory and file structure saved to {output_json}")
