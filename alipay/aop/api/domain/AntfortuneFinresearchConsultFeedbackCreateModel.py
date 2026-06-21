#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneFinresearchConsultFeedbackCreateModel(AlipayModel):
    answer: Optional[str] = None
    comment: Optional[str] = None
    consult_id: Optional[str] = None
    identity_id: Optional[str] = None
    operate_type: Optional[str] = None
    question: Optional[str] = None
    session_id: Optional[str] = None
