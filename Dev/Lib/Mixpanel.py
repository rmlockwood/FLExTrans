#   MixPanel
#
#   Daniel Swanson
#   SIL International
#   9/6/2024
#
#   Version 3.17.1 - 12/11/26 - Ron Lockwood
#    Send nothing (and ask nothing) in a headless run, such as the automated testbed. Added the code description block at the top with an overview, the opt-out question and code structure.
#
#   Version 3.17 - 8/26/26 - Ron Lockwood
#    Bumped version.
#
#   Version 3.16.1 - 7/11/26 - Ron Lockwood
#    Lint fixes.
#
#   Version 3.16 - 7/11/26 - Ron Lockwood
#    Show the FLExTrans window icon on the usage-statistics opt-out message box.
#
#   Version 3.15.1 - 3/6/26 - Ron Lockwood
#    Upgraded to PyQt6 and Python 3.13.
#
#   Version 3.14 - 5/29/25 - Ron Lockwood
#    Added localization capability.
#
#   Version 3.13 - 3/10/25 - Ron Lockwood
#    Bumped to 3.13.
#
#   Version 3.12 - 11/2/24 - Ron Lockwood
#    Bumped to 3.12.
#
#   Version 3.11.1 - 9/11/24 - Ron Lockwood
#    Use new write config parameter to create setting if missing.
#
#   Version 3.11 - 9/6/24 - Ron Lockwood
#    Enhanced the functions to check for an opt out question. Use the Write Config Value function
#
#   OVERVIEW (AI generated, then edited)
#
#   Sends anonymous usage statistics to the online service Mixpanel, so the FLExTrans developers can see which modules get used and with which FLExTrans versions. Each module calls
#   LogModuleStarted() near the top of its main function. Nothing personally identifiable is sent: just a random user id, the FLExTrans version, the module name and version, and the IP address
#   (which Mixpanel uses for a rough location). Every failure - no network, Mixpanel down, a bad setting - is swallowed, because statistics must never stop a module from running.
#
#   THE OPT-OUT QUESTION
#
#   The first time a module logs, GetUserID() asks the user in a message box whether to opt out. The answer is stored in FlexTrans.config (LogStatistics plus LogStatisticsOptOutQuestion = y so it
#   isn't asked again), and the random user id is created and stored the first time statistics are allowed.
#
#   HEADLESS RUNS
#
#   When Utils.isHeadless() is true (the automated testbed runner sets it), LogModuleStarted() returns straight away. That keeps test runs out of the usage numbers, and it matters for more than
#   tidiness: a project whose config never answered the opt-out question would otherwise pop up the message box and hang the unattended run.
#
#   CODE STRUCTURE
#
#   GetIPAddress() looks up the public IP once per session (cached). GetUserID() asks the opt-out question if needed and returns the stored or new user id, or None when statistics are off.
#   LogModuleStarted() is the only function modules call; it uses the other two and sends the 'Started Module' event.
#

import functools
import os
import mixpanel

from PyQt6.QtCore import QCoreApplication
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QMessageBox, QApplication

import ReadConfig
import FTPaths
import Utils

# Define _translate for convenience
_translate = QCoreApplication.translate

# Only retrieve the IP address once per session
@functools.cache
def GetIPAddress():
    import urllib.request
    return urllib.request.urlopen('http://ifconfig.me/ip').read().decode('utf-8')

def GetUserID(configMap, report):

    got_answer = False

    opt_out_asked = ReadConfig.getConfigVal(configMap, ReadConfig.LOG_STATISTICS_OPT_OUT_QUESTION,
                                          None, giveError=False)
    if opt_out_asked == 'n' or opt_out_asked is None:

        msgBox = QMessageBox()
        msgBox.setWindowIcon(QIcon(os.path.join(FTPaths.TOOLS_DIR, 'FLExTransWindowIcon.ico')))
        msgBox.setIcon(QMessageBox.Icon.Question)
        msgBox.setText(_translate('Mixpanel', "FLExTrans would like to send usage statistics to FLExTrans developers. "+\
                                    "No personally identifiable information is sent. These anonymous statistics will help with future development. "+\
                                    "Do you want to opt out of sending usage statistics?"))
        msgBox.setWindowTitle(_translate('Mixpanel', "FLExTrans Usage"))
        msgBox.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        result = msgBox.exec()
        
        if result == QMessageBox.StandardButton.Yes:

            ReadConfig.writeConfigValue(report, ReadConfig.LOG_STATISTICS, 'n', createIfMissing=True)
            ReadConfig.writeConfigValue(report, ReadConfig.LOG_STATISTICS_OPT_OUT_QUESTION, 'y', createIfMissing=True)
            return None
        else:
            ReadConfig.writeConfigValue(report, ReadConfig.LOG_STATISTICS_OPT_OUT_QUESTION, 'y', createIfMissing=True)
            ReadConfig.writeConfigValue(report, ReadConfig.LOG_STATISTICS, 'y', createIfMissing=True)
            got_answer = True

    if not got_answer:

        should_stat = ReadConfig.getConfigVal(configMap, ReadConfig.LOG_STATISTICS,
                                            None, giveError=False)
        if should_stat != 'y':
            return None

    userid = ReadConfig.getConfigVal(configMap, ReadConfig.LOG_STATISTICS_USER_ID,
                                     None, giveError=False)
    if not userid:
        import uuid
        userid = str(uuid.uuid1())
        ReadConfig.writeConfigValue(report, ReadConfig.LOG_STATISTICS_USER_ID, userid, createIfMissing=True)

    return userid

def LogModuleStarted(configMap, report, module_name, module_version):

    # Don't log (or ask the opt-out question) in an unattended run, e.g. the automated testbed; the question's message box would hang it, and test runs shouldn't count as usage
    if Utils.isHeadless():

        return

    TOKEN = '6ff276f1801f0d98cb8d73ce12355c83'
    try:
        userid = GetUserID(configMap, report)
        if userid is None:
            return

        mp = mixpanel.Mixpanel(TOKEN)

        import Version # type: ignore
        mp.people_set(userid, {'FLExTrans Version': Version.Version})

        mp.track(userid, 'Started Module',
                 {'Module': module_name, 'Module Version': module_version,
                  'ip': GetIPAddress()})
    except:
        # fail silently
        pass
