import os
import re


class envEditor:

    def __init__(self):
        pass

    # def update_env_variable(self, key: str, value: str, env_path: str ):
    #     """
    #     Update or add an environment varia
    #     e in a .env file.

    #     Parameters:
    #         env_path (str): Path to the .env file
    #         key (str): Environment variable name
    #         value (str): Environment variable value
    #     """
    #     lines = []
    #     found = False

    #     # Read existing file if it exists
    #     if os.path.exists(env_path):
    #         with open(env_path, "r") as f:
    #             for line in f:
    #                 if line.strip().startswith(f"{key}"):
    #                     lines.append(f"{key} = \"{value}\"\n")
    #                     found = True
    #                 else:
    #                     lines.append(line)

    #     # If variable not found, append it
    #     if not found:
    #         return 5 # error no such var
    #     #     lines.append(f"{key}={value}\n")

    #     # Write back to file
    #     with open(env_path, "w") as f:
    #         f.writelines(lines)
    #         f.flush()

    #     return f"{key} updated to {value}"

    def update_env_variable(self, key: str, value: str, env_path: str):
        """
        Update or add an environment variable in a .env file.
        Preserves spacing and quoting style.
        """
        lines = []
        found = False

        if os.path.exists(env_path):
            with open(env_path, "r") as f:
                for line in f:
                    if "=" in line:
                        k, v = line.split("=", 1)
                        if k.strip() == key:
                            # Preserve original spacing around '='
                            prefix = k.rstrip() + " = "
                            # Always write quoted value
                            lines.append(f'{prefix}"{value}"\n')
                            found = True
                        else:
                            lines.append(line)
                    else:
                        lines.append(line)

        if not found:
            return 5  # error: no such var

        with open(env_path, "w") as f:
            f.writelines(lines)
            f.flush()

        return f"{key} updated to {value}"


    def extract_change_parts(self,message_body: str) -> tuple[str, str, str] | None:
        """
        Extracts the variable, value, and passfrchange after 'change' in a message.
        Returns a tuple (variable, value, passfrchange) or None if no match is found.
        """
        # Match: change <var> <value> <passfrchange>
        match = re.search(r"change\s+(\w+)\s+(\w+)\s+(\w+)", message_body, re.IGNORECASE)
        if match:
            return match.group(1), match.group(2), match.group(3)
        return None

        # # Example usage:
        # msg1 = "change num 1234 passfrchange"
        # msg2 = "please change token 5678 passfrchange"
        # msg3 = "change var value passfrchange"

        # print(extract_change_parts(msg1))  # ('num', '1234', 'passfrchange')
        # print(extract_change_parts(msg2))  # ('token', '5678', 'passfrchange')
        # print(extract_change_parts(msg3))  # ('var', 'value', 'passfrchange')

    def extract_excel_arg(self, message_body: str) -> str | None:
        """
        Extracts the single argument after 'excel' in a message.
        Returns the argument string or None if no match is found.
        """
        match = re.search(r"excel\s+(\S+)", message_body, re.IGNORECASE)
        if match:
            return match.group(1)
        return None
