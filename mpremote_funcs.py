"""مولّد تلقائياً — مكتبة mpremote لـ APL.

مكتبة mpremote للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mpremote، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPREMOTE_FUNCS = {
    "مبريموت_ترانسبورت_ترانسبورت": "mpremote.transport.Transport",
    "مبريموت_ترانسبورت_ترانسبورت_خطأ": "mpremote.transport.TransportError",
    "مبريموت_ترانسبورت_ترانسبورت_فس_برينتفيل": "mpremote.transport.Transport.fs_printfile",
    "مبريموت_ترانسبورت_ترانسبورت_فس_تاوتشفيل": "mpremote.transport.Transport.fs_touchfile",
    "مبريموت_ترانسبورت_ترانسبورت_فس_حالة": "mpremote.transport.Transport.fs_stat",
    "مبريموت_ترانسبورت_ترانسبورت_فس_رمدير": "mpremote.transport.Transport.fs_rmdir",
    "مبريموت_ترانسبورت_ترانسبورت_فس_رمفيل": "mpremote.transport.Transport.fs_rmfile",
    "مبريموت_ترانسبورت_ترانسبورت_فس_ريدفيل": "mpremote.transport.Transport.fs_readfile",
    "مبريموت_ترانسبورت_ترانسبورت_فس_ليستدير": "mpremote.transport.Transport.fs_listdir",
    "مبريموت_ترانسبورت_ترانسبورت_فس_مكدير": "mpremote.transport.Transport.fs_mkdir",
    "مبريموت_ترانسبورت_ترانسبورت_فس_هاشفيل": "mpremote.transport.Transport.fs_hashfile",
    "مبريموت_ترانسبورت_ترانسبورت_فس_وريتيفيل": "mpremote.transport.Transport.fs_writefile",
    "مبريموت_ترانسبورت_ترانسبورت_فس_يسدير": "mpremote.transport.Transport.fs_isdir",
    "مبريموت_ترانسبورت_ترانسبورت_فس_يكسيستس": "mpremote.transport.Transport.fs_exists",
    "مبريموت_ترانسبورت_ترانسبورت_يكسيك_خطأ": "mpremote.transport.TransportExecError",
    "مبريموت_ترانسبورت_ستداوت_اكتب_بايتات": "mpremote.transport.stdout_write_bytes",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند": "mpremote.transport_serial.PyboardCommand",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_أغلق": "mpremote.transport_serial.PyboardCommand.do_close",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_ابحث": "mpremote.transport_serial.PyboardCommand.do_seek",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_احذف": "mpremote.transport_serial.PyboardCommand.do_remove",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_افتح": "mpremote.transport_serial.PyboardCommand.do_open",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_اقرأ": "mpremote.transport_serial.PyboardCommand.do_read",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_اكتب": "mpremote.transport_serial.PyboardCommand.do_write",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_حالة": "mpremote.transport_serial.PyboardCommand.do_stat",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_رمدير": "mpremote.transport_serial.PyboardCommand.do_rmdir",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_ريدلين": "mpremote.transport_serial.PyboardCommand.do_readline",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_رينام": "mpremote.transport_serial.PyboardCommand.do_rename",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_مكدير": "mpremote.transport_serial.PyboardCommand.do_mkdir",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_يليستدير_التالي": "mpremote.transport_serial.PyboardCommand.do_ilistdir_next",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_دو_يليستدير_بدء": "mpremote.transport_serial.PyboardCommand.do_ilistdir_start",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_رد_بايتات": "mpremote.transport_serial.PyboardCommand.rd_bytes",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_رد_س_32": "mpremote.transport_serial.PyboardCommand.rd_s32",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_رد_س_8": "mpremote.transport_serial.PyboardCommand.rd_s8",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_رد_نص": "mpremote.transport_serial.PyboardCommand.rd_str",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_سجل_كمد": "mpremote.transport_serial.PyboardCommand.log_cmd",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_مسار_تشيك": "mpremote.transport_serial.PyboardCommand.path_check",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_ور_بايتات": "mpremote.transport_serial.PyboardCommand.wr_bytes",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_ور_س_32": "mpremote.transport_serial.PyboardCommand.wr_s32",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_ور_س_8": "mpremote.transport_serial.PyboardCommand.wr_s8",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_ور_نص": "mpremote.transport_serial.PyboardCommand.wr_str",
    "مبريموت_ترانسبورت_سيريال_بيبورد_كوماند_ور_و_32": "mpremote.transport_serial.PyboardCommand.wr_u32",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت": "mpremote.transport_serial.SerialTransport",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_أغلق": "mpremote.transport_serial.SerialTransport.close",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_اقرأ_ونتيل": "mpremote.transport_serial.SerialTransport.read_until",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_اكتب_كترل_د": "mpremote.transport_serial.SerialTransport.write_ctrl_d",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_راو_باست_اكتب": "mpremote.transport_serial.SerialTransport.raw_paste_write",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_فولو": "mpremote.transport_serial.SerialTransport.follow",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_ماونت_لوكال": "mpremote.transport_serial.SerialTransport.mount_local",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_وماونت_لوكال": "mpremote.transport_serial.SerialTransport.umount_local",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_يفال": "mpremote.transport_serial.SerialTransport.eval",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_يكسيت_راو_ريبل": "mpremote.transport_serial.SerialTransport.exit_raw_repl",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_يكسيك": "mpremote.transport_serial.SerialTransport.exec",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_يكسيك_راو": "mpremote.transport_serial.SerialTransport.exec_raw",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_يكسيك_راو_نو_فولو": "mpremote.transport_serial.SerialTransport.exec_raw_no_follow",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_يكسيكفيل": "mpremote.transport_serial.SerialTransport.execfile",
    "مبريموت_ترانسبورت_سيريال_سيريال_ترانسبورت_ينتير_راو_ريبل": "mpremote.transport_serial.SerialTransport.enter_raw_repl",
    "مبريموت_ترانسبورت_سيريال_سيريال_ينتيرسيبت": "mpremote.transport_serial.SerialIntercept",
    "مبريموت_ترانسبورت_سيريال_سيريال_ينتيرسيبت_أغلق": "mpremote.transport_serial.SerialIntercept.close",
    "مبريموت_ترانسبورت_سيريال_سيريال_ينتيرسيبت_اقرأ": "mpremote.transport_serial.SerialIntercept.read",
    "مبريموت_ترانسبورت_سيريال_سيريال_ينتيرسيبت_اكتب": "mpremote.transport_serial.SerialIntercept.write",
    "مبريموت_ترانسبورت_سيريال_سيريال_ينتيرسيبت_ين_ويتينج": "mpremote.transport_serial.SerialIntercept.inWaiting",
    "مبريموت_رومفس_انسخ_ريكورسيفيلي": "mpremote.romfs.copy_recursively",
    "مبريموت_رومفس_فس_روم_وريتير": "mpremote.romfs.VfsRomWriter",
    "مبريموت_رومفس_فس_روم_وريتير_فيناليس": "mpremote.romfs.VfsRomWriter.finalise",
    "مبريموت_رومفس_فس_روم_وريتير_كلوسيدير": "mpremote.romfs.VfsRomWriter.closedir",
    "مبريموت_رومفس_فس_روم_وريتير_مكداتا": "mpremote.romfs.VfsRomWriter.mkdata",
    "مبريموت_رومفس_فس_روم_وريتير_مكفيل": "mpremote.romfs.VfsRomWriter.mkfile",
    "مبريموت_رومفس_فس_روم_وريتير_وبيندير": "mpremote.romfs.VfsRomWriter.opendir",
    "مبريموت_رومفس_ماك_رومفس": "mpremote.romfs.make_romfs",
    "مبريموت_ريبل_دو_ريبل": "mpremote.repl.do_repl",
    "مبريموت_ريبل_دو_ريبل_مين_لوب": "mpremote.repl.do_repl_main_loop",
    "مبريموت_كوماندس_دو_ديسكونيكت": "mpremote.commands.do_disconnect",
    "مبريموت_كوماندس_دو_رتك": "mpremote.commands.do_rtc",
    "مبريموت_كوماندس_دو_رومفس": "mpremote.commands.do_romfs",
    "مبريموت_كوماندس_دو_ريسوم": "mpremote.commands.do_resume",
    "مبريموت_كوماندس_دو_سوفت_ريسيت": "mpremote.commands.do_soft_reset",
    "مبريموت_كوماندس_دو_شغّل": "mpremote.commands.do_run",
    "مبريموت_كوماندس_دو_فيليسيستيم": "mpremote.commands.do_filesystem",
    "مبريموت_كوماندس_دو_فيليسيستيم_تري": "mpremote.commands.do_filesystem_tree",
    "مبريموت_كوماندس_دو_فيليسيستيم_ريكورسيف_رم": "mpremote.commands.do_filesystem_recursive_rm",
    "مبريموت_كوماندس_دو_فيليسيستيم_ريكورسيف_كب": "mpremote.commands.do_filesystem_recursive_cp",
    "مبريموت_كوماندس_دو_فيليسيستيم_كب": "mpremote.commands.do_filesystem_cp",
    "مبريموت_كوماندس_دو_كونيكت": "mpremote.commands.do_connect",
    "مبريموت_كوماندس_دو_ماونت": "mpremote.commands.do_mount",
    "مبريموت_كوماندس_دو_وماونت": "mpremote.commands.do_umount",
    "مبريموت_كوماندس_دو_يديت": "mpremote.commands.do_edit",
    "مبريموت_كوماندس_دو_يفال": "mpremote.commands.do_eval",
    "مبريموت_كوماندس_دو_يكسيك": "mpremote.commands.do_exec",
    "مبريموت_كوماندس_شو_بروجريس_بار": "mpremote.commands.show_progress_bar",
    "مبريموت_كوماندس_كوماند_خطأ": "mpremote.commands.CommandError",
    "مبريموت_كوماندس_هومان_حجم": "mpremote.commands.human_size",
    "مبريموت_كونسول_كونسول_بوسيكس": "mpremote.console.ConsolePosix",
    "مبريموت_كونسول_كونسول_بوسيكس_اكتب": "mpremote.console.ConsolePosix.write",
    "مبريموت_كونسول_كونسول_بوسيكس_ريدتشار": "mpremote.console.ConsolePosix.readchar",
    "مبريموت_كونسول_كونسول_بوسيكس_ويتشار": "mpremote.console.ConsolePosix.waitchar",
    "مبريموت_كونسول_كونسول_بوسيكس_يكسيت": "mpremote.console.ConsolePosix.exit",
    "مبريموت_كونسول_كونسول_بوسيكس_ينتير": "mpremote.console.ConsolePosix.enter",
    "مبريموت_كونسول_كونسول_نوافذ": "mpremote.console.ConsoleWindows",
    "مبريموت_كونسول_كونسول_نوافذ_اكتب": "mpremote.console.ConsoleWindows.write",
    "مبريموت_كونسول_كونسول_نوافذ_ريدتشار": "mpremote.console.ConsoleWindows.readchar",
    "مبريموت_كونسول_كونسول_نوافذ_كونفيجور_ونيكود_اوتبوت": "mpremote.console.ConsoleWindows.configure_unicode_output",
    "مبريموت_كونسول_كونسول_نوافذ_ويتشار": "mpremote.console.ConsoleWindows.waitchar",
    "مبريموت_كونسول_كونسول_نوافذ_يكسيت": "mpremote.console.ConsoleWindows.exit",
    "مبريموت_كونسول_كونسول_نوافذ_ين_ويتينج": "mpremote.console.ConsoleWindows.inWaiting",
    "مبريموت_كونسول_كونسول_نوافذ_ينابل_فت_نمط": "mpremote.console.ConsoleWindows.enable_vt_mode",
    "مبريموت_كونسول_كونسول_نوافذ_ينتير": "mpremote.console.ConsoleWindows.enter",
    "مبريموت_ميب_دو_ميب": "mpremote.mip.do_mip",
    "مبريموت_مين_ارجبارس_رتك": "mpremote.main.argparse_rtc",
    "مبريموت_مين_ارجبارس_رومفس": "mpremote.main.argparse_romfs",
    "مبريموت_مين_ارجبارس_ريبل": "mpremote.main.argparse_repl",
    "مبريموت_مين_ارجبارس_شغّل": "mpremote.main.argparse_run",
    "مبريموت_مين_ارجبارس_فيليسيستيم": "mpremote.main.argparse_filesystem",
    "مبريموت_مين_ارجبارس_كونيكت": "mpremote.main.argparse_connect",
    "مبريموت_مين_ارجبارس_لاشيء": "mpremote.main.argparse_none",
    "مبريموت_مين_ارجبارس_ماونت": "mpremote.main.argparse_mount",
    "مبريموت_مين_ارجبارس_ميب": "mpremote.main.argparse_mip",
    "مبريموت_مين_ارجبارس_نوم": "mpremote.main.argparse_sleep",
    "مبريموت_مين_ارجبارس_يديت": "mpremote.main.argparse_edit",
    "مبريموت_مين_ارجبارس_يفال": "mpremote.main.argparse_eval",
    "مبريموت_مين_ارجبارس_يكسيك": "mpremote.main.argparse_exec",
    "مبريموت_مين_بريبار_كوماند_يكسبانسيونس": "mpremote.main.prepare_command_expansions",
    "مبريموت_مين_حالة": "mpremote.main.State",
    "مبريموت_مين_حالة_ديد_اكتيون": "mpremote.main.State.did_action",
    "مبريموت_مين_حالة_شغّل_ريبل_عند_كومبليتيون": "mpremote.main.State.run_repl_on_completion",
    "مبريموت_مين_حالة_ينسور_راو_ريبل": "mpremote.main.State.ensure_raw_repl",
    "مبريموت_مين_حالة_ينسور_فريندلي_ريبل": "mpremote.main.State.ensure_friendly_repl",
    "مبريموت_مين_حالة_ينسور_كونيكتيد": "mpremote.main.State.ensure_connected",
    "مبريموت_مين_حمّل_وسير_إعداد": "mpremote.main.load_user_config",
    "مبريموت_مين_دو_فيرسيون": "mpremote.main.do_version",
    "مبريموت_مين_دو_كوماند_يكسبانسيون": "mpremote.main.do_command_expansion",
    "مبريموت_مين_دو_نوم": "mpremote.main.do_sleep",
    "مبريموت_مين_دو_هيلب": "mpremote.main.do_help",
    "مبريموت_مين_مين": "mpremote.main.main",
}

MPREMOTE_CONSTS = {
    "مبريموت_ترانسبورت_سيريال_EPERM": "mpremote.transport_serial.EPERM",
    "مبريموت_ترانسبورت_سيريال_VID_سيليكون_LABS": "mpremote.transport_serial.VID_SILICON_LABS",
    "مبريموت_ترانسبورت_سيريال_VT_ينابليد": "mpremote.transport_serial.VT_ENABLED",
    "مبريموت_ترانسبورت_سيريال_ينوتي": "mpremote.transport_serial.ENOTTY",
    "مبريموت_رومفس_فس_روم_وريتير_ROMFS_ريكورد_KIND_DATA_بوينتير": "mpremote.romfs.VfsRomWriter.ROMFS_RECORD_KIND_DATA_POINTER",
    "مبريموت_رومفس_فس_روم_وريتير_ROMFS_ريكورد_KIND_DATA_فيرباتيم": "mpremote.romfs.VfsRomWriter.ROMFS_RECORD_KIND_DATA_VERBATIM",
    "مبريموت_رومفس_فس_روم_وريتير_ROMFS_ريكورد_KIND_FILE": "mpremote.romfs.VfsRomWriter.ROMFS_RECORD_KIND_FILE",
    "مبريموت_رومفس_فس_روم_وريتير_ROMFS_ريكورد_KIND_بادينج": "mpremote.romfs.VfsRomWriter.ROMFS_RECORD_KIND_PADDING",
    "مبريموت_رومفس_فس_روم_وريتير_ROMFS_ريكورد_KIND_ديريكتوري": "mpremote.romfs.VfsRomWriter.ROMFS_RECORD_KIND_DIRECTORY",
    "مبريموت_رومفس_فس_روم_وريتير_ROMFS_ريكورد_KIND_ونوسيد": "mpremote.romfs.VfsRomWriter.ROMFS_RECORD_KIND_UNUSED",
    "مبريموت_رومفس_فس_روم_وريتير_ROMFS_هيدير": "mpremote.romfs.VfsRomWriter.ROMFS_HEADER",
    "مبريموت_كونسول_VT_ينابليد": "mpremote.console.VT_ENABLED",
}

IMPORT_MODULES = ['mpremote', 'mpremote.commands', 'mpremote.console', 'mpremote.main', 'mpremote.mip', 'mpremote.repl', 'mpremote.romfs', 'mpremote.transport', 'mpremote.transport_serial']
IMPORT_CHECK = r"(?<![\w.])(?:mpremote)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPREMOTE_HELP = [
    "# mpremote - مكتبة mpremote للغة APL",
]

_MPREMOTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mpremote_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPREMOTE_CONSTS:
        return MPREMOTE_CONSTS[word]
    if word in MPREMOTE_FUNCS:
        return MPREMOTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPREMOTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPREMOTE_TOKEN.sub(_mpremote_replace, text)
