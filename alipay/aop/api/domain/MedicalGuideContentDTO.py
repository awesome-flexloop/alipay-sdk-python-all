#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalGuideCardDTO import MedicalGuideCardDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalGuideContentDTO(AlipayModel):
    card: Optional[MedicalGuideCardDTO] = None
    text: Optional[str] = None
