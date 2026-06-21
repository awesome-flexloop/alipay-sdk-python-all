#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalGuideContentDTO import MedicalGuideContentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalGuideDialogDTO(AlipayModel):
    chat_id: Optional[str] = None
    content: Optional[MedicalGuideContentDTO] = None
    question: Optional[str] = None
    question_type: Optional[str] = None
