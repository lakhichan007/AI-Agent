from tools import (get_current_time,roll_dice,generate_secure_password,read_file);

def execute_tool(tool_name):
    if(tool_name == "get_current_time"):
        return get_current_time()

    elif(tool_name == "roll_dice"):
        return roll_dice()

    elif(tool_name == "generate_secure_password"):
        return generate_secure_password()
        
    else:
        return None
