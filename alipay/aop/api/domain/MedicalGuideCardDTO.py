#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalGuideCardData import MedicalGuideCardData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalGuideCardDTO(AlipayModel):
    card_data: Optional[MedicalGuideCardData] = None
    template_code: Optional[str] = None
