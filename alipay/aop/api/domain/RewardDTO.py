#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RewardDTO(AlipayModel):
    reward_display_info: Optional[str] = None
    reward_id: Optional[str] = None
