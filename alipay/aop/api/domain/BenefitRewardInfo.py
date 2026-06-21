#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitRight import BenefitRight
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRewardInfo(AlipayModel):
    id: Optional[str] = None
    out_right_id: Optional[str] = None
    right_list: Optional[List[BenefitRight]] = None
