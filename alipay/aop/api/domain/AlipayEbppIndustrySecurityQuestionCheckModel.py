#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySecurityQuestionCheckModel(AlipayModel):
    chat_id: Optional[str] = None
    identify_id: Optional[str] = None
    open_id: Optional[str] = None
    question: Optional[str] = None
    question_format: Optional[str] = None
    session_id: Optional[str] = None
    user_id: Optional[str] = None
