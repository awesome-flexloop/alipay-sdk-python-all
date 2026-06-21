#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsLessonBackstageSyncModel(AlipayModel):
    deliver_end_time: Optional[str] = None
    deliver_start_time: Optional[str] = None
    lesson_calorie: Optional[str] = None
    lesson_charge_type: Optional[str] = None
    lesson_duration: Optional[str] = None
    lesson_ext_tag: Optional[str] = None
    lesson_image: Optional[str] = None
    lesson_intro: Optional[str] = None
    lesson_intro_image: Optional[str] = None
    lesson_limit_free_end_time: Optional[str] = None
    lesson_limit_free_start_time: Optional[str] = None
    lesson_name: Optional[str] = None
    lesson_out_id: Optional[str] = None
    lesson_source: Optional[str] = None
    lesson_tag: Optional[str] = None
    lesson_type: Optional[str] = None
    lesson_url: Optional[str] = None
    version_no: Optional[str] = None
