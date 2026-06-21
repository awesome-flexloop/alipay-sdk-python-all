#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DentalInquiryArchivesDiseaseLevelInfo(AlipayModel):
    level_code: Optional[str] = None
    level_name: Optional[str] = None
    level_text: Optional[str] = None
