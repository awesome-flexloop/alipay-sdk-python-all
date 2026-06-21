#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityRewardConfig import ActivityRewardConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityReward(AlipayModel):
    reward_config: Optional[ActivityRewardConfig] = None
    unavailable_status: Optional[str] = None
    use_status: Optional[str] = None
