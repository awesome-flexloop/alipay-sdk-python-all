#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitDisplayInfoResponse import BenefitDisplayInfoResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRewardConfig(AlipayModel):
    display_info: Optional[BenefitDisplayInfoResponse] = None
    id: Optional[str] = None
    source_id: Optional[str] = None
