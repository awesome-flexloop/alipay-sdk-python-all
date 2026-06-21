#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsLessonUserlessonrecordSyncModel(AlipayModel):
    data_source: Optional[str] = None
    lesson_out_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    record_time: Optional[str] = None
    study_calorie: Optional[str] = None
    study_duration: Optional[str] = None
    user_id: Optional[str] = None
