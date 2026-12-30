
import os
import re

def check_imports(directory):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.jsx'):
                path = os.path.join(root, file)
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # Find all imported icons from lucide-react
                    lucide_match = re.search(r"import\s+{(.*?)}\s+from\s+'lucide-react'", content)
                    if lucide_match:
                        imported_icons = [i.strip() for i in lucide_match.group(1).split(',')]
                        # Also check for aliases like "Image as ImageIcon"
                        cleaned_icons = []
                        for icon in imported_icons:
                            if ' as ' in icon:
                                cleaned_icons.append(icon.split(' as ')[1])
                            else:
                                cleaned_icons.append(icon)
                        
                        # Find all used icons (CamelCase words followed by a space and 'className' or 'size' or '/>' or '>')
                        # This is a bit heuristic
                        used_icons = re.findall(r'<([A-Z][a-zA-Z0-9]+)\s', content)
                        
                        for used in used_icons:
                            if used not in cleaned_icons and used not in ['Link', 'NavLink', 'Routes', 'Route', 'BrowserRouter', 'Router', 'AuthProvider', 'PrivateRoute', 'App', 'Header', 'Footer', 'Home', 'About', 'Events', 'Gallery', 'Blogs', 'Contact', 'Sponsor', 'AuthPages', 'TeamDashboard', 'AdminDashboard', 'Carousel']:
                                # Exclude common non-lucide components (this is a bit manual)
                                # Check if it's imported from elsewhere
                                if f"import {used}" not in content and f"import {{ {used}" not in content:
                                    print(f"Potential missing import in {path}: {used}")

check_imports('c:\\Users\\HP\\Desktop\\The_New_Hope_Foundation\\frontend\\src')
