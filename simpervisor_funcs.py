"""مولّد تلقائياً — مكتبة simpervisor لـ APL.

مكتبة simpervisor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simpervisor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPERVISOR_FUNCS = {
    "سيمبيرفيسور_اتيكسيتاسينك_أضف_هاندلير": "simpervisor.atexitasync.add_handler",
    "سيمبيرفيسور_اتيكسيتاسينك_احذف_هاندلير": "simpervisor.atexitasync.remove_handler",
    "سيمبيرفيسور_بروسيس_POSIX_بروسيس": "simpervisor.process.POSIXProcess",
    "سيمبيرفيسور_بروسيس_POSIX_بروسيس_انتظار": "simpervisor.process.POSIXProcess.wait",
    "سيمبيرفيسور_بروسيس_POSIX_بروسيس_بدء": "simpervisor.process.POSIXProcess.start",
    "سيمبيرفيسور_بروسيس_POSIX_بروسيس_جلب_كيل_سيجنال": "simpervisor.process.POSIXProcess.get_kill_signal",
    "سيمبيرفيسور_بروسيس_بروسيس": "simpervisor.process.Process",
    "سيمبيرفيسور_بروسيس_بروسيس_انتظار": "simpervisor.process.Process.wait",
    "سيمبيرفيسور_بروسيس_بروسيس_بدء": "simpervisor.process.Process.start",
    "سيمبيرفيسور_بروسيس_بروسيس_جلب_كيل_سيجنال": "simpervisor.process.Process.get_kill_signal",
    "سيمبيرفيسور_بروسيس_بروسيس_سيند_سيجنال": "simpervisor.process.Process.send_signal",
    "سيمبيرفيسور_بروسيس_سوبيرفيسيد_بروسيس": "simpervisor.process.SupervisedProcess",
    "سيمبيرفيسور_بروسيس_سوبيرفيسيد_بروسيس_بدء": "simpervisor.process.SupervisedProcess.start",
    "سيمبيرفيسور_بروسيس_سوبيرفيسيد_بروسيس_تيرمينات": "simpervisor.process.SupervisedProcess.terminate",
    "سيمبيرفيسور_بروسيس_سوبيرفيسيد_بروسيس_ريدي": "simpervisor.process.SupervisedProcess.ready",
    "سيمبيرفيسور_بروسيس_سوبيرفيسيد_بروسيس_كيل": "simpervisor.process.SupervisedProcess.kill",
    "سيمبيرفيسور_بروسيس_كيليد_بروسيس_خطأ": "simpervisor.process.KilledProcessError",
    "سيمبيرفيسور_بروسيس_نوافذ_بروسيس": "simpervisor.process.WindowsProcess",
    "سيمبيرفيسور_بروسيس_نوافذ_بروسيس_انتظار": "simpervisor.process.WindowsProcess.wait",
    "سيمبيرفيسور_بروسيس_نوافذ_بروسيس_بدء": "simpervisor.process.WindowsProcess.start",
    "سيمبيرفيسور_بروسيس_نوافذ_بروسيس_جلب_كيل_سيجنال": "simpervisor.process.WindowsProcess.get_kill_signal",
}

SIMPERVISOR_CONSTS = {
}

IMPORT_MODULES = ['simpervisor', 'simpervisor.atexitasync', 'simpervisor.process']
IMPORT_CHECK = r"(?<![\w.])(?:simpervisor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPERVISOR_HELP = [
    "# simpervisor - مكتبة simpervisor للغة APL",
]

_SIMPERVISOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simpervisor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPERVISOR_CONSTS:
        return SIMPERVISOR_CONSTS[word]
    if word in SIMPERVISOR_FUNCS:
        return SIMPERVISOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPERVISOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPERVISOR_TOKEN.sub(_simpervisor_replace, text)
