#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserSportshealthQuestionnaireCompleteModel(AlipayModel):
    biz_no: Optional[str] = None
    open_id: Optional[str] = None
    survey_result: Optional[str] = None
    survey_type: Optional[str] = None
    user_id: Optional[str] = None
