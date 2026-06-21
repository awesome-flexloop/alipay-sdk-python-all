#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitDisplayInfoResponse import BenefitDisplayInfoResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRight(AlipayModel):
    display_info: Optional[BenefitDisplayInfoResponse] = None
