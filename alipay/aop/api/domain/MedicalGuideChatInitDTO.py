#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalGuideContentDTO import MedicalGuideContentDTO
from alipay.aop.api.domain.MedicalGuideDialogDTO import MedicalGuideDialogDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalGuideChatInitDTO(AlipayModel):
    content: Optional[MedicalGuideContentDTO] = None
    dialog_history: Optional[List[MedicalGuideDialogDTO]] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    session_id: Optional[str] = None
