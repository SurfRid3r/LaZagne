from lazagne.config.manage_modules import get_modules_names
from lazagne.softwares.browsers.firefox_browsers import mozilla_based_module_location

all_hidden_imports_module_names = get_modules_names() + [mozilla_based_module_location]
hiddenimports = [package_name for package_name, module_name in all_hidden_imports_module_names]

if __name__ == "__main__":
    print("\r\n".join(hiddenimports))
