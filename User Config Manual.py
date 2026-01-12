test_settings = {
    'theme': 'Dark',
    'notifications': 'Enabled',
    'volume': 'High'
}


def add_setting(settings=dict, key_value_pairs=tuple):
    key, value = key_value_pairs
    key = key.lower()
    value = value.lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(settings=dict, key_value_pairs=tuple):
    key, value = key_value_pairs
    key = key.lower()
    value = value.lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def delete_setting(settings, key):
    key = key.lower()

    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"


def view_settings(settings=dict):
    if not settings:
        return 'No setting available.'

    result = 'Current user settings:\n'
    for key, value in settings.items():
        capitalized_key = key.capitalize()
        result += f'{capitalized_key}: {value}\n'

    return result


print(add_setting(test_settings, key_value_pairs=('Brightness', '80%')))
print(update_setting(test_settings, key_value_pairs=('Brightness', '50%')))
print(delete_setting(test_settings, 'Theme'))
print(view_settings(test_settings))










