# مكتبة tripo3d للغة APL

مكتبة tripo3d للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tripo3d`.

## التثبيت

```
عمار مكتبة تحميل tripo3d
```

أو من داخل مشروعك:

```apl
استورد tripo3d
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tripo3d`، فلازم تكون متسطبة:

```
pip install tripo3d
```

## الكلمات اللي بتضيفها

**129 عنصراً عربياً** (الدوال: 77، الثوابت: 52).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تريبو_3_د_جيو_وتيلس_جلب_تشينا_مينلاند_ستاتوس` | `tripo3d.geo_utils.get_china_mainland_status` | دالة |
| `تريبو_3_د_جيو_وتيلس_جيو_ديتيكتور` | `tripo3d.geo_utils.GeoDetector` | دالة |
| `تريبو_3_د_جيو_وتيلس_جيو_ديتيكتور_ديتيكت_لوكاتيون` | `tripo3d.geo_utils.GeoDetector.detect_location` | دالة |
| `تريبو_3_د_جيو_وتيلس_جيو_ديتيكتور_هل_تشينا_مينلاند` | `tripo3d.geo_utils.GeoDetector.is_china_mainland` | دالة |
| `تريبو_3_د_جيو_وتيلس_ديتيكت_تشينا_مينلاند_تزامن` | `tripo3d.geo_utils.detect_china_mainland_sync` | دالة |
| `تريبو_3_د_جيو_وتيلس_ضبط_تشينا_مينلاند_ستاتوس` | `tripo3d.geo_utils.set_china_mainland_status` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت` | `tripo3d.client.TripoClient` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_أغلق` | `tripo3d.client.TripoClient.close` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_إنشاء_تاسك` | `tripo3d.client.TripoClient.create_task` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_انتظار_فور_تاسك` | `tripo3d.client.TripoClient.wait_for_task` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_بريسيجن_وبلود` | `tripo3d.client.TripoClient.presign_upload` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_تشيك_ريجابل` | `tripo3d.client.TripoClient.check_riggable` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_تيكستور_موديل` | `tripo3d.client.TripoClient.texture_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_جلب_بالانك` | `tripo3d.client.TripoClient.get_balance` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_جلب_تاسك` | `tripo3d.client.TripoClient.get_task` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_جلب_تاسكس` | `tripo3d.client.TripoClient.get_tasks` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_جلب_وساج` | `tripo3d.client.TripoClient.get_usage` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_جينيرات_مولتيفيو_يماج` | `tripo3d.client.TripoClient.generate_multiview_image` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_جينيرات_يماج` | `tripo3d.client.TripoClient.generate_image` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_دونلود_تاسك_موديلس` | `tripo3d.client.TripoClient.download_task_models` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_دونلود_رينديريد_يماج` | `tripo3d.client.TripoClient.download_rendered_image` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_دونلود_ملف` | `tripo3d.client.TripoClient.download_file` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ريتارجيت` | `tripo3d.client.TripoClient.retarget` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ريتارجيت_انيماتيون` | `tripo3d.client.TripoClient.retarget_animation` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ريج` | `tripo3d.client.TripoClient.rig` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ريج_تشيك` | `tripo3d.client.TripoClient.rig_check` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ريج_موديل` | `tripo3d.client.TripoClient.rig_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ريفين_موديل` | `tripo3d.client.TripoClient.refine_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ستيليز_موديل` | `tripo3d.client.TripoClient.stylize_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_سمارت_لوبولي` | `tripo3d.client.TripoClient.smart_lowpoly` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_قائمة_تاسكس` | `tripo3d.client.TripoClient.list_tasks` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_كونفيرت_موديل` | `tripo3d.client.TripoClient.convert_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_مولتيفيو_إلى_موديل` | `tripo3d.client.TripoClient.multiview_to_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ميش_ديسيمات` | `tripo3d.client.TripoClient.mesh_decimate` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ميش_سيجمينت` | `tripo3d.client.TripoClient.mesh_segment` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ميش_سيجمينتاتيون` | `tripo3d.client.TripoClient.mesh_segmentation` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ميش_كومبليت` | `tripo3d.client.TripoClient.mesh_complete` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ميش_كومبليتيون` | `tripo3d.client.TripoClient.mesh_completion` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_ميش_وف` | `tripo3d.client.TripoClient.mesh_uv` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_نص_إلى_موديل` | `tripo3d.client.TripoClient.text_to_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_نص_إلى_يماج` | `tripo3d.client.TripoClient.text_to_image` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_وبلود_ملف` | `tripo3d.client.TripoClient.upload_file` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يديت_مولتيفيو` | `tripo3d.client.TripoClient.edit_multiview` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يديت_مولتيفيو_يماج` | `tripo3d.client.TripoClient.edit_multiview_image` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_ديبث` | `tripo3d.client.TripoClient.image_to_depth` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_سبلات` | `tripo3d.client.TripoClient.image_to_splat` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_موديل` | `tripo3d.client.TripoClient.image_to_model` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_مولتيفيو` | `tripo3d.client.TripoClient.image_to_multiview` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يماج_إلى_يماج` | `tripo3d.client.TripoClient.image_to_image` | دالة |
| `تريبو_3_د_كلينت_تريبو_كلينت_يمبورت_موديل` | `tripo3d.client.TripoClient.import_model` | دالة |
| `تريبو_3_د_موديلس_انيماتيون` | `tripo3d.models.Animation` | دالة |
| `تريبو_3_د_موديلس_باتش_تاسك_نتيجة` | `tripo3d.models.BatchTaskResult` | دالة |
| `تريبو_3_د_موديلس_باتش_تاسك_نتيجة_فروم_قاموس` | `tripo3d.models.BatchTaskResult.from_dict` | دالة |
| `تريبو_3_د_موديلس_بالانك` | `tripo3d.models.Balance` | دالة |
| `تريبو_3_د_موديلس_بالانك_فروم_قاموس` | `tripo3d.models.Balance.from_dict` | دالة |
| `تريبو_3_د_موديلس_بريسيجنيد_وبلود` | `tripo3d.models.PresignedUpload` | دالة |
| `تريبو_3_د_موديلس_بريسيجنيد_وبلود_فروم_قاموس` | `tripo3d.models.PresignedUpload.from_dict` | دالة |
| `تريبو_3_د_موديلس_بوست_ستيل` | `tripo3d.models.PostStyle` | دالة |
| `تريبو_3_د_موديلس_تاسك` | `tripo3d.models.Task` | دالة |
| `تريبو_3_د_موديلس_تاسك_اوتبوت` | `tripo3d.models.TaskOutput` | دالة |
| `تريبو_3_د_موديلس_تاسك_اوتبوت_فروم_قاموس` | `tripo3d.models.TaskOutput.from_dict` | دالة |
| `تريبو_3_د_موديلس_تاسك_ستاتوس` | `tripo3d.models.TaskStatus` | دالة |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_فروم_وير` | `tripo3d.models.TaskStatus.from_wire` | دالة |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_هل_تيرمينال` | `tripo3d.models.TaskStatus.is_terminal` | دالة |
| `تريبو_3_د_موديلس_تاسك_فروم_قاموس` | `tripo3d.models.Task.from_dict` | دالة |
| `تريبو_3_د_موديلس_تاسك_هل_تيرمينال` | `tripo3d.models.Task.is_terminal` | دالة |
| `تريبو_3_د_موديلس_تاسك_وساج_عنصر` | `tripo3d.models.TaskUsageItem` | دالة |
| `تريبو_3_د_موديلس_تاسك_وساج_عنصر_فروم_قاموس` | `tripo3d.models.TaskUsageItem.from_dict` | دالة |
| `تريبو_3_د_موديلس_ريج_سبيك` | `tripo3d.models.RigSpec` | دالة |
| `تريبو_3_د_موديلس_ريج_نوع` | `tripo3d.models.RigType` | دالة |
| `تريبو_3_د_يكسيبتيونس_تريبو_API_خطأ` | `tripo3d.exceptions.TripoAPIError` | دالة |
| `تريبو_3_د_يكسيبتيونس_تريبو_بول_مهلة_خطأ` | `tripo3d.exceptions.TripoPollTimeoutError` | دالة |
| `تريبو_3_د_يكسيبتيونس_تريبو_خطأ` | `tripo3d.exceptions.TripoError` | دالة |
| `تريبو_3_د_يكسيبتيونس_تريبو_ريكويست_خطأ` | `tripo3d.exceptions.TripoRequestError` | دالة |
| `تريبو_3_د_يكسيبتيونس_تريبو_فاليداتيون_خطأ` | `tripo3d.exceptions.TripoValidationError` | دالة |
| `تريبو_3_د_ينبوتس_كلاسيفي` | `tripo3d.inputs.classify` | دالة |
| `تريبو_3_د_ينبوتس_لوكس_ليك_مسار` | `tripo3d.inputs.looks_like_path` | دالة |
| `تريبو_3_د_كلينت_BASE_URL_CN` | `tripo3d.client.BASE_URL_CN` | ثابت |
| `تريبو_3_د_كلينت_BASE_URL_جلوبال` | `tripo3d.client.BASE_URL_GLOBAL` | ثابت |
| `تريبو_3_د_كلينت_FILE_TOKEN` | `tripo3d.client.FILE_TOKEN` | ثابت |
| `تريبو_3_د_كلينت_LOCAL_FILE` | `tripo3d.client.LOCAL_FILE` | ثابت |
| `تريبو_3_د_كلينت_تريبو_كلينت_سيجمينت_V2_MODEL` | `tripo3d.client.TripoClient.SEGMENT_V2_MODEL` | ثابت |
| `تريبو_3_د_كلينت_تريبو_كلينت_مولتيبارت_MAX_BYTES` | `tripo3d.client.TripoClient.MULTIPART_MAX_BYTES` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_CLIMB` | `tripo3d.models.Animation.CLIMB` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_DIVE` | `tripo3d.models.Animation.DIVE` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_FALL` | `tripo3d.models.Animation.FALL` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_HURT` | `tripo3d.models.Animation.HURT` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_IDLE` | `tripo3d.models.Animation.IDLE` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_JUMP` | `tripo3d.models.Animation.JUMP` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_RUN` | `tripo3d.models.Animation.RUN` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_SHOOT` | `tripo3d.models.Animation.SHOOT` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_SLASH` | `tripo3d.models.Animation.SLASH` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_TURN` | `tripo3d.models.Animation.TURN` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_WALK` | `tripo3d.models.Animation.WALK` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_اكواتيك_MARCH` | `tripo3d.models.Animation.AQUATIC_MARCH` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_سيربينتين_MARCH` | `tripo3d.models.Animation.SERPENTINE_MARCH` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_كوادروبيد_WALK` | `tripo3d.models.Animation.QUADRUPED_WALK` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_هيكسابود_WALK` | `tripo3d.models.Animation.HEXAPOD_WALK` | ثابت |
| `تريبو_3_د_موديلس_انيماتيون_وكتوبود_WALK` | `tripo3d.models.Animation.OCTOPOD_WALK` | ثابت |
| `تريبو_3_د_موديلس_بوست_ستيل_LEGO` | `tripo3d.models.PostStyle.LEGO` | ثابت |
| `تريبو_3_د_موديلس_بوست_ستيل_VOXEL` | `tripo3d.models.PostStyle.VOXEL` | ثابت |
| `تريبو_3_د_موديلس_بوست_ستيل_فورونوي` | `tripo3d.models.PostStyle.VORONOI` | ثابت |
| `تريبو_3_د_موديلس_بوست_ستيل_مينيكرافت` | `tripo3d.models.PostStyle.MINECRAFT` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_بانيد` | `tripo3d.models.TaskStatus.BANNED` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_رونينج` | `tripo3d.models.TaskStatus.RUNNING` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_سوكسيس` | `tripo3d.models.TaskStatus.SUCCESS` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_فيليد` | `tripo3d.models.TaskStatus.FAILED` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_كانسيليد` | `tripo3d.models.TaskStatus.CANCELLED` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_كويويد` | `tripo3d.models.TaskStatus.QUEUED` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_منتهي` | `tripo3d.models.TaskStatus.EXPIRED` | ثابت |
| `تريبو_3_د_موديلس_تاسك_ستاتوس_ونكنون` | `tripo3d.models.TaskStatus.UNKNOWN` | ثابت |
| `تريبو_3_د_موديلس_ريج_سبيك_TRIPO` | `tripo3d.models.RigSpec.TRIPO` | ثابت |
| `تريبو_3_د_موديلس_ريج_سبيك_UNITY` | `tripo3d.models.RigSpec.UNITY` | ثابت |
| `تريبو_3_د_موديلس_ريج_سبيك_VRM` | `tripo3d.models.RigSpec.VRM` | ثابت |
| `تريبو_3_د_موديلس_ريج_سبيك_اكتوركور` | `tripo3d.models.RigSpec.ACTORCORE` | ثابت |
| `تريبو_3_د_موديلس_ريج_سبيك_ميكسامو` | `tripo3d.models.RigSpec.MIXAMO` | ثابت |
| `تريبو_3_د_موديلس_ريج_سبيك_ونريل` | `tripo3d.models.RigSpec.UNREAL` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_AVIAN` | `tripo3d.models.RigType.AVIAN` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_BIPED` | `tripo3d.models.RigType.BIPED` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_اكواتيك` | `tripo3d.models.RigType.AQUATIC` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_سيربينتين` | `tripo3d.models.RigType.SERPENTINE` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_كوادروبيد` | `tripo3d.models.RigType.QUADRUPED` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_هيكسابود` | `tripo3d.models.RigType.HEXAPOD` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_وثيرس` | `tripo3d.models.RigType.OTHERS` | ثابت |
| `تريبو_3_د_موديلس_ريج_نوع_وكتوبود` | `tripo3d.models.RigType.OCTOPOD` | ثابت |
| `تريبو_3_د_ينبوتس_FILE_TOKEN` | `tripo3d.inputs.FILE_TOKEN` | ثابت |
| `تريبو_3_د_ينبوتس_LOCAL_FILE` | `tripo3d.inputs.LOCAL_FILE` | ثابت |
| `تريبو_3_د_ينبوتس_TASK_ID` | `tripo3d.inputs.TASK_ID` | ثابت |
| `تريبو_3_د_ينبوتس_URL` | `tripo3d.inputs.URL` | ثابت |
