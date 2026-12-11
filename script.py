import sys
import shutil
import configparser
from pathlib import Path


def get_dir( ) -> Path | None:
    base = Path.home( ) / 'AppData' / 'Roaming' / 'Mozilla' / 'Firefox'
    #
    config = configparser.ConfigParser ( interpolation = None )
    config.read( base / 'profiles.ini' )
    #
    for section in config.sections( ):
        if section.startswith( 'Profile' ) and config[section].get( 'Default' ) == '1':
            path = config[section].get ( 'Path' )
            #
            if path:
                profile_path = Path( path )
                if not profile_path.is_absolute( ):
                    profile_path = base / path
                #
                if profile_path.exists( ):
                    return profile_path
    #
    return None


def main( ):
    profile_dir = get_dir( )
    #
    if not profile_dir:
        sys.exit( 1 )
    #
    user_js = profile_dir / 'user.js'
    #
    if user_js.exists( ):
        shutil.copy2( user_js, user_js.with_suffix( '.js.bak' ) )
    #
    try:
        user_js.write_text(
            'user_pref("browser.nova.enabled", false);\n'
            'user_pref("browser.newtabpage.activity-stream.nova.enabled", false);\n',
            encoding = 'utf-8'
        )
    except OSError:
        print( "Failed make sure you are admin and Firefox is closed" )
        sys.exit ( 1 )
    #
    print( "Success" )


if __name__ == '__main__':
    main( )
