import json
import os
from pprint import pprint

import lib.tools.exceptions as local_exceptions
from lib.tools.objects.serialization.json.ultra import UltraJsonSerializer


def x_is_in_one_of_these_strings(x, list_of_strings):
    """
    It's a weird function name, but it does exactly what it says on the tin
    Given a list of strings, it will check if x_coordinate is in any of them
    :param x:
    :param list_of_strings:
    :return:
    """

    for string in list_of_strings:
        if x in string:
            return True
    return False


def we_are_debugging(obviously=False, pedantic_mode_names=False, disabled_greedy_modes=None):
    """
    Has "Greedy modes" which will check the runtime environment for debugging variables
    and assume that you're actively working on the code, and it should print
    :param obviously: The user passed in debug=True, we are obviously debugging
    :param pedantic_mode_names: You remember the mode names precisely (Default: False)
    :param disabled_greedy_modes: A list of greedy modes to disable
    :return:
    """
    if disabled_greedy_modes is None:
        disabled_greedy_modes = []

    runtime_env = os.getenv('ENV')

    if obviously:
        # The user explicitly set it, ignore everything else
        return True

    # This is definitely production
    if runtime_env and 'prod' in runtime_env.lower():
        return False

    # When you set debug, you've got options
    # This way, you only have to declare it once
    check_env_var = True
    check_globals = True
    check_locals = True

    # Check for disabled modes
    if pedantic_mode_names and disabled_greedy_modes:
        # You remember the mode name exactly
        if 'env_var' in disabled_greedy_modes:
            check_env_var = False
        if 'globals' in disabled_greedy_modes:
            check_globals = False
        if 'locals' in disabled_greedy_modes:
            check_locals = False
    elif disabled_greedy_modes:
        # You vaguely remember the mode name
        if x_is_in_one_of_these_strings('env', disabled_greedy_modes):
            check_env_var = False
        if x_is_in_one_of_these_strings('globals', disabled_greedy_modes):
            check_globals = False
        if x_is_in_one_of_these_strings('locals', disabled_greedy_modes):
            check_locals = False

    # Enable modes
    enabled_debug_modes = []
    if check_env_var:
        debug_env_var = os.getenv('DEBUG')
        enabled_debug_modes.append(debug_env_var)
    if check_globals:
        debug_global = x_is_in_one_of_these_strings('DEBUG', globals())
        enabled_debug_modes.append(debug_global)
    if check_locals:
        debug_local = x_is_in_one_of_these_strings('debug', locals())
        enabled_debug_modes.append(debug_local)

    # Determine if we're debugging
    if any(enabled_debug_modes):
        return True


def dump_json(dictionary_object, pretty=True, filename=None, path=None, to_string=False, **kwargs):
    # Check if the user specified an indent value
    if 'indent' in kwargs:
        indent = kwargs.pop('indent')
    # If they didn't , see if they wanted it in pretty form
    elif pretty:
        indent = 2
    else:
        indent = 0
    dump_args = {
        'indent': indent,
        'cls': UltraJsonSerializer,
        **kwargs
    }
    if filename and path:
        file_path = os.path.join(path, filename)
        with open(file_path, 'w') as outfile:
            json.dump(dictionary_object, outfile, **dump_args)
        return file_path
    elif to_string:
        return json.dumps(dictionary_object, **dump_args)
    else:
        raise local_exceptions.InvalidParameterCombinationException(
            "One of (filename and path) or (to_string) must be truthy")


def dprint(*args, debug=False, pprinted=False, is_json=False, log_generator=None, log_directory=None, **kwargs):
    """
    (Debug-Print)
    When you want to print, but only when we're debugging. Not in production
    :param debug: Allows you to set debug at calltime
    :param pprinted: If True, args and kwargs will be passed to pprint, please be aware of the difference in syntax
    :param is_json: If True, we will treat args and kwargs as JSON
    :return: None
    """
    # Pull out our kwargs so they don't get passed down
    pop_args = ['debug', 'pprinted', 'is_json', 'log_generator', 'log_directory']
    kwargs = {k: v for k, v in kwargs.items() if k not in pop_args}

    # Short Circuit so we don't clutter production
    if not we_are_debugging(obviously=debug):
        print("Debugging disabled")
        return None

    if is_json:
        if pprinted:
            if len(args) > 1:
                output = []
                for arg in args:
                    output.append(dump_json(arg, to_string=True, **kwargs))
                dumped_json = dump_json(output, to_string=True)
            else:
                dumped_json = dump_json(args[0], to_string=True, **kwargs)
        else:
            if len(args) > 1:
                output = []
                for arg in args:
                    output.append(dump_json(arg, to_string=True, pretty=False, **kwargs))
                dumped_json = dump_json(output, to_string=True, pretty=False, **kwargs)
            else:
                dumped_json = dump_json(args[0], to_string=True, pretty=False, **kwargs)
        dprint(dumped_json, pprinted=pprinted)
    elif pprinted:
        pprint(*args, **kwargs)
    else:
        print(*args, **kwargs)
