#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CissExerciseReportRecord import CissExerciseReportRecord
from alipay.aop.api.domain.CissSportsGuidance import CissSportsGuidance
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserSportshealthCissexerciseSubmitModel(AlipayModel):
    age: Optional[str] = None
    age_group: Optional[str] = None
    date: Optional[str] = None
    exercise_data: Optional[List[CissExerciseReportRecord]] = None
    identification_number: Optional[str] = None
    openid: Optional[str] = None
    sex: Optional[str] = None
    sports_guidance: Optional[List[CissSportsGuidance]] = None
    user_id: Optional[str] = None
