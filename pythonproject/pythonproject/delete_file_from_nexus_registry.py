import requests # type: ignore

# Configuration
nexus_url = "http://your-nexus-url"
repository = "your-repo-name"  # e.g., "docker-hosted", "maven-releases"
username = "admin"
password = "your-password"

# Optional filters for search (you can adapt these to narrow down by name, group, etc.)
search_params = {
    "repository": repository,
    "name": "your-artifact-name"  # Optional: filter by artifact name
}

# Step 1: Search for components to get their IDs
search_url = f"{nexus_url}/service/rest/v1/components"
response = requests.get(search_url, params=search_params, auth=(username, password))

if response.status_code != 200:
    print("Failed to fetch components:", response.text)
    exit(1)

components = response.json().get('items', [])
if not components:
    print("No components found matching the criteria.")
    exit(0)

# Step 2: Delete each matching component
for comp in components:
    comp_id = comp.get('id')
    name = comp.get('name')
    version = comp.get('version')

    delete_url = f"{nexus_url}/service/rest/v1/components/{comp_id}"
    del_response = requests.delete(delete_url, auth=(username, password))

    if del_response.status_code == 204:
        print(f"Deleted: {name}:{version} (ID: {comp_id})")
    else:
        print(f"Failed to delete {name}:{version} (ID: {comp_id}):", del_response.text)
