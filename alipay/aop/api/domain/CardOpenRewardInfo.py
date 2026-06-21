#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityReward import ActivityReward
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardOpenRewardInfo(AlipayModel):
    ldp_code: Optional[str] = None
    rewards: Optional[List[ActivityReward]] = None
