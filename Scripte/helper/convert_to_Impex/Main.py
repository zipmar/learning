# -*- coding: utf-8 -*-

HEADER: str = "INSERT_UPDATE ResourceMessage;key[unique=true];message[lang=de]"  # impex header


def escape(text: str) -> str:
    return '"' + text.strip().replace('"', '""') + '"'


def run():
    with open('base.impex', 'w') as neu:
        neu.write(HEADER + "\n")

        with open('base.properties', 'r') as properties:
            propertiy_split = {}
            for zeile in properties:
                if not zeile.startswith('#') and not zeile.startswith('\n') and len(zeile) > 0:
                    s = zeile.split('=', 1)
                    propertiy_split[s[0]] = s[1].strip()
                    neu.write('; ' + escape(s[0]) + ' ; ' + escape(s[1]) + '\n')


if __name__ == '__main__':
    run()
