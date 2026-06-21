#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryQualificationInfoKt(AlipayModel):
    industry_qualification_image: Optional[str] = None
    industry_qualification_type: Optional[str] = None
