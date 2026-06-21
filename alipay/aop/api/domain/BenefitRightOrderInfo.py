#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitRewardConfig import BenefitRewardConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitRightOrderInfo(AlipayModel):
    order_id: Optional[str] = None
    reward_config: Optional[BenefitRewardConfig] = None
    status: Optional[str] = None
    unavailable_status: Optional[str] = None
    use_status: Optional[str] = None
