#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataIntelligentdiagnosisSendModel(AlipayModel):
    chat_id: Optional[str] = None
    open_id: Optional[str] = None
    outer_user_no: Optional[str] = None
    outer_user_type: Optional[str] = None
    question: Optional[str] = None
    question_type: Optional[str] = None
    session_id: Optional[str] = None
    source_type: Optional[str] = None
