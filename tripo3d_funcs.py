"""مولّد تلقائياً — مكتبة tripo3d لـ APL.

مكتبة tripo3d للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tripo3d، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRIPO3D_FUNCS = {
    "تريبو_3_د_جيو_وتيلس_جلب_تشينا_مينلاند_ستاتوس": "tripo3d.geo_utils.get_china_mainland_status",
    "تريبو_3_د_جيو_وتيلس_جيو_ديتيكتور": "tripo3d.geo_utils.GeoDetector",
    "تريبو_3_د_جيو_وتيلس_جيو_ديتيكتور_ديتيكت_لوكاتيون": "tripo3d.geo_utils.GeoDetector.detect_location",
    "تريبو_3_د_جيو_وتيلس_جيو_ديتيكتور_هل_تشينا_مينلاند": "tripo3d.geo_utils.GeoDetector.is_china_mainland",
    "تريبو_3_د_جيو_وتيلس_ديتيكت_تشينا_مينلاند_تزامن": "tripo3d.geo_utils.detect_china_mainland_sync",
    "تريبو_3_د_جيو_وتيلس_ضبط_تشينا_مينلاند_ستاتوس": "tripo3d.geo_utils.set_china_mainland_status",
    "تريبو_3_د_كلينت_تريبو_كلينت": "tripo3d.client.TripoClient",
    "تريبو_3_د_كلينت_تريبو_كلينت_أغلق": "tripo3d.client.TripoClient.close",
    "تريبو_3_د_كلينت_تريبو_كلينت_إنشاء_تاسك": "tripo3d.client.TripoClient.create_task",
    "تريبو_3_د_كلينت_تريبو_كلينت_انتظار_فور_تاسك": "tripo3d.client.TripoClient.wait_for_task",
    "تريبو_3_د_كلينت_تريبو_كلينت_بريسيجن_وبلود": "tripo3d.client.TripoClient.presign_upload",
    "تريبو_3_د_كلينت_تريبو_كلينت_تشيك_ريجابل": "tripo3d.client.TripoClient.check_riggable",
    "تريبو_3_د_كلينت_تريبو_كلينت_تيكستور_موديل": "tripo3d.client.TripoClient.texture_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_جلب_بالانك": "tripo3d.client.TripoClient.get_balance",
    "تريبو_3_د_كلينت_تريبو_كلينت_جلب_تاسك": "tripo3d.client.TripoClient.get_task",
    "تريبو_3_د_كلينت_تريبو_كلينت_جلب_تاسكس": "tripo3d.client.TripoClient.get_tasks",
    "تريبو_3_د_كلينت_تريبو_كلينت_جلب_وساج": "tripo3d.client.TripoClient.get_usage",
    "تريبو_3_د_كلينت_تريبو_كلينت_جينيرات_مولتيفيو_يماج": "tripo3d.client.TripoClient.generate_multiview_image",
    "تريبو_3_د_كلينت_تريبو_كلينت_جينيرات_يماج": "tripo3d.client.TripoClient.generate_image",
    "تريبو_3_د_كلينت_تريبو_كلينت_دونلود_تاسك_موديلس": "tripo3d.client.TripoClient.download_task_models",
    "تريبو_3_د_كلينت_تريبو_كلينت_دونلود_رينديريد_يماج": "tripo3d.client.TripoClient.download_rendered_image",
    "تريبو_3_د_كلينت_تريبو_كلينت_دونلود_ملف": "tripo3d.client.TripoClient.download_file",
    "تريبو_3_د_كلينت_تريبو_كلينت_ريتارجيت": "tripo3d.client.TripoClient.retarget",
    "تريبو_3_د_كلينت_تريبو_كلينت_ريتارجيت_انيماتيون": "tripo3d.client.TripoClient.retarget_animation",
    "تريبو_3_د_كلينت_تريبو_كلينت_ريج": "tripo3d.client.TripoClient.rig",
    "تريبو_3_د_كلينت_تريبو_كلينت_ريج_تشيك": "tripo3d.client.TripoClient.rig_check",
    "تريبو_3_د_كلينت_تريبو_كلينت_ريج_موديل": "tripo3d.client.TripoClient.rig_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_ريفين_موديل": "tripo3d.client.TripoClient.refine_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_ستيليز_موديل": "tripo3d.client.TripoClient.stylize_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_سمارت_لوبولي": "tripo3d.client.TripoClient.smart_lowpoly",
    "تريبو_3_د_كلينت_تريبو_كلينت_قائمة_تاسكس": "tripo3d.client.TripoClient.list_tasks",
    "تريبو_3_د_كلينت_تريبو_كلينت_كونفيرت_موديل": "tripo3d.client.TripoClient.convert_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_مولتيفيو_إلى_موديل": "tripo3d.client.TripoClient.multiview_to_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_ميش_ديسيمات": "tripo3d.client.TripoClient.mesh_decimate",
    "تريبو_3_د_كلينت_تريبو_كلينت_ميش_سيجمينت": "tripo3d.client.TripoClient.mesh_segment",
    "تريبو_3_د_كلينت_تريبو_كلينت_ميش_سيجمينتاتيون": "tripo3d.client.TripoClient.mesh_segmentation",
    "تريبو_3_د_كلينت_تريبو_كلينت_ميش_كومبليت": "tripo3d.client.TripoClient.mesh_complete",
    "تريبو_3_د_كلينت_تريبو_كلينت_ميش_كومبليتيون": "tripo3d.client.TripoClient.mesh_completion",
    "تريبو_3_د_كلينت_تريبو_كلينت_ميش_وف": "tripo3d.client.TripoClient.mesh_uv",
    "تريبو_3_د_كلينت_تريبو_كلينت_نص_إلى_موديل": "tripo3d.client.TripoClient.text_to_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_نص_إلى_يماج": "tripo3d.client.TripoClient.text_to_image",
    "تريبو_3_د_كلينت_تريبو_كلينت_وبلود_ملف": "tripo3d.client.TripoClient.upload_file",
    "تريبو_3_د_كلينت_تريبو_كلينت_يديت_مولتيفيو": "tripo3d.client.TripoClient.edit_multiview",
    "تريبو_3_د_كلينت_تريبو_كلينت_يديت_مولتيفيو_يماج": "tripo3d.client.TripoClient.edit_multiview_image",
    "تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_ديبث": "tripo3d.client.TripoClient.image_to_depth",
    "تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_سبلات": "tripo3d.client.TripoClient.image_to_splat",
    "تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_موديل": "tripo3d.client.TripoClient.image_to_model",
    "تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_مولتيفيو": "tripo3d.client.TripoClient.image_to_multiview",
    "تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_يماج": "tripo3d.client.TripoClient.image_to_image",
    "تريبو_3_د_كلينت_تريبو_كلينت_يمبورت_موديل": "tripo3d.client.TripoClient.import_model",
    "تريبو_3_د_موديلس_انيماتيون": "tripo3d.models.Animation",
    "تريبو_3_د_موديلس_باتش_تاسك_نتيجة": "tripo3d.models.BatchTaskResult",
    "تريبو_3_د_موديلس_باتش_تاسك_نتيجة_فروم_قاموس": "tripo3d.models.BatchTaskResult.from_dict",
    "تريبو_3_د_موديلس_بالانك": "tripo3d.models.Balance",
    "تريبو_3_د_موديلس_بالانك_فروم_قاموس": "tripo3d.models.Balance.from_dict",
    "تريبو_3_د_موديلس_بريسيجنيد_وبلود": "tripo3d.models.PresignedUpload",
    "تريبو_3_د_موديلس_بريسيجنيد_وبلود_فروم_قاموس": "tripo3d.models.PresignedUpload.from_dict",
    "تريبو_3_د_موديلس_بوست_ستيل": "tripo3d.models.PostStyle",
    "تريبو_3_د_موديلس_تاسك": "tripo3d.models.Task",
    "تريبو_3_د_موديلس_تاسك_اوتبوت": "tripo3d.models.TaskOutput",
    "تريبو_3_د_موديلس_تاسك_اوتبوت_فروم_قاموس": "tripo3d.models.TaskOutput.from_dict",
    "تريبو_3_د_موديلس_تاسك_ستاتوس": "tripo3d.models.TaskStatus",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_فروم_وير": "tripo3d.models.TaskStatus.from_wire",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_هل_تيرمينال": "tripo3d.models.TaskStatus.is_terminal",
    "تريبو_3_د_موديلس_تاسك_فروم_قاموس": "tripo3d.models.Task.from_dict",
    "تريبو_3_د_موديلس_تاسك_هل_تيرمينال": "tripo3d.models.Task.is_terminal",
    "تريبو_3_د_موديلس_تاسك_وساج_عنصر": "tripo3d.models.TaskUsageItem",
    "تريبو_3_د_موديلس_تاسك_وساج_عنصر_فروم_قاموس": "tripo3d.models.TaskUsageItem.from_dict",
    "تريبو_3_د_موديلس_ريج_سبيك": "tripo3d.models.RigSpec",
    "تريبو_3_د_موديلس_ريج_نوع": "tripo3d.models.RigType",
    "تريبو_3_د_يكسيبتيونس_تريبو_API_خطأ": "tripo3d.exceptions.TripoAPIError",
    "تريبو_3_د_يكسيبتيونس_تريبو_بول_مهلة_خطأ": "tripo3d.exceptions.TripoPollTimeoutError",
    "تريبو_3_د_يكسيبتيونس_تريبو_خطأ": "tripo3d.exceptions.TripoError",
    "تريبو_3_د_يكسيبتيونس_تريبو_ريكويست_خطأ": "tripo3d.exceptions.TripoRequestError",
    "تريبو_3_د_يكسيبتيونس_تريبو_فاليداتيون_خطأ": "tripo3d.exceptions.TripoValidationError",
    "تريبو_3_د_ينبوتس_كلاسيفي": "tripo3d.inputs.classify",
    "تريبو_3_د_ينبوتس_لوكس_ليك_مسار": "tripo3d.inputs.looks_like_path",
}

TRIPO3D_CONSTS = {
    "تريبو_3_د_كلينت_BASE_URL_CN": "tripo3d.client.BASE_URL_CN",
    "تريبو_3_د_كلينت_BASE_URL_جلوبال": "tripo3d.client.BASE_URL_GLOBAL",
    "تريبو_3_د_كلينت_FILE_TOKEN": "tripo3d.client.FILE_TOKEN",
    "تريبو_3_د_كلينت_LOCAL_FILE": "tripo3d.client.LOCAL_FILE",
    "تريبو_3_د_كلينت_تريبو_كلينت_سيجمينت_V2_MODEL": "tripo3d.client.TripoClient.SEGMENT_V2_MODEL",
    "تريبو_3_د_كلينت_تريبو_كلينت_مولتيبارت_MAX_BYTES": "tripo3d.client.TripoClient.MULTIPART_MAX_BYTES",
    "تريبو_3_د_موديلس_انيماتيون_CLIMB": "tripo3d.models.Animation.CLIMB",
    "تريبو_3_د_موديلس_انيماتيون_DIVE": "tripo3d.models.Animation.DIVE",
    "تريبو_3_د_موديلس_انيماتيون_FALL": "tripo3d.models.Animation.FALL",
    "تريبو_3_د_موديلس_انيماتيون_HURT": "tripo3d.models.Animation.HURT",
    "تريبو_3_د_موديلس_انيماتيون_IDLE": "tripo3d.models.Animation.IDLE",
    "تريبو_3_د_موديلس_انيماتيون_JUMP": "tripo3d.models.Animation.JUMP",
    "تريبو_3_د_موديلس_انيماتيون_RUN": "tripo3d.models.Animation.RUN",
    "تريبو_3_د_موديلس_انيماتيون_SHOOT": "tripo3d.models.Animation.SHOOT",
    "تريبو_3_د_موديلس_انيماتيون_SLASH": "tripo3d.models.Animation.SLASH",
    "تريبو_3_د_موديلس_انيماتيون_TURN": "tripo3d.models.Animation.TURN",
    "تريبو_3_د_موديلس_انيماتيون_WALK": "tripo3d.models.Animation.WALK",
    "تريبو_3_د_موديلس_انيماتيون_اكواتيك_MARCH": "tripo3d.models.Animation.AQUATIC_MARCH",
    "تريبو_3_د_موديلس_انيماتيون_سيربينتين_MARCH": "tripo3d.models.Animation.SERPENTINE_MARCH",
    "تريبو_3_د_موديلس_انيماتيون_كوادروبيد_WALK": "tripo3d.models.Animation.QUADRUPED_WALK",
    "تريبو_3_د_موديلس_انيماتيون_هيكسابود_WALK": "tripo3d.models.Animation.HEXAPOD_WALK",
    "تريبو_3_د_موديلس_انيماتيون_وكتوبود_WALK": "tripo3d.models.Animation.OCTOPOD_WALK",
    "تريبو_3_د_موديلس_بوست_ستيل_LEGO": "tripo3d.models.PostStyle.LEGO",
    "تريبو_3_د_موديلس_بوست_ستيل_VOXEL": "tripo3d.models.PostStyle.VOXEL",
    "تريبو_3_د_موديلس_بوست_ستيل_فورونوي": "tripo3d.models.PostStyle.VORONOI",
    "تريبو_3_د_موديلس_بوست_ستيل_مينيكرافت": "tripo3d.models.PostStyle.MINECRAFT",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_بانيد": "tripo3d.models.TaskStatus.BANNED",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_رونينج": "tripo3d.models.TaskStatus.RUNNING",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_سوكسيس": "tripo3d.models.TaskStatus.SUCCESS",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_فيليد": "tripo3d.models.TaskStatus.FAILED",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_كانسيليد": "tripo3d.models.TaskStatus.CANCELLED",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_كويويد": "tripo3d.models.TaskStatus.QUEUED",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_منتهي": "tripo3d.models.TaskStatus.EXPIRED",
    "تريبو_3_د_موديلس_تاسك_ستاتوس_ونكنون": "tripo3d.models.TaskStatus.UNKNOWN",
    "تريبو_3_د_موديلس_ريج_سبيك_TRIPO": "tripo3d.models.RigSpec.TRIPO",
    "تريبو_3_د_موديلس_ريج_سبيك_UNITY": "tripo3d.models.RigSpec.UNITY",
    "تريبو_3_د_موديلس_ريج_سبيك_VRM": "tripo3d.models.RigSpec.VRM",
    "تريبو_3_د_موديلس_ريج_سبيك_اكتوركور": "tripo3d.models.RigSpec.ACTORCORE",
    "تريبو_3_د_موديلس_ريج_سبيك_ميكسامو": "tripo3d.models.RigSpec.MIXAMO",
    "تريبو_3_د_موديلس_ريج_سبيك_ونريل": "tripo3d.models.RigSpec.UNREAL",
    "تريبو_3_د_موديلس_ريج_نوع_AVIAN": "tripo3d.models.RigType.AVIAN",
    "تريبو_3_د_موديلس_ريج_نوع_BIPED": "tripo3d.models.RigType.BIPED",
    "تريبو_3_د_موديلس_ريج_نوع_اكواتيك": "tripo3d.models.RigType.AQUATIC",
    "تريبو_3_د_موديلس_ريج_نوع_سيربينتين": "tripo3d.models.RigType.SERPENTINE",
    "تريبو_3_د_موديلس_ريج_نوع_كوادروبيد": "tripo3d.models.RigType.QUADRUPED",
    "تريبو_3_د_موديلس_ريج_نوع_هيكسابود": "tripo3d.models.RigType.HEXAPOD",
    "تريبو_3_د_موديلس_ريج_نوع_وثيرس": "tripo3d.models.RigType.OTHERS",
    "تريبو_3_د_موديلس_ريج_نوع_وكتوبود": "tripo3d.models.RigType.OCTOPOD",
    "تريبو_3_د_ينبوتس_FILE_TOKEN": "tripo3d.inputs.FILE_TOKEN",
    "تريبو_3_د_ينبوتس_LOCAL_FILE": "tripo3d.inputs.LOCAL_FILE",
    "تريبو_3_د_ينبوتس_TASK_ID": "tripo3d.inputs.TASK_ID",
    "تريبو_3_د_ينبوتس_URL": "tripo3d.inputs.URL",
}

IMPORT_MODULES = ['tripo3d', 'tripo3d.client', 'tripo3d.exceptions', 'tripo3d.geo_utils', 'tripo3d.inputs', 'tripo3d.models']
IMPORT_CHECK = r"(?<![\w.])(?:tripo3d)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRIPO3D_HELP = [
    "# tripo3d - مكتبة tripo3d للغة APL",
]

_TRIPO3D_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tripo3d_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRIPO3D_CONSTS:
        return TRIPO3D_CONSTS[word]
    if word in TRIPO3D_FUNCS:
        return TRIPO3D_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRIPO3D_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRIPO3D_TOKEN.sub(_tripo3d_replace, text)
