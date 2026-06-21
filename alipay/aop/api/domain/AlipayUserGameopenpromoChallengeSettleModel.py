#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGameopenpromoChallengeSettleModel(AlipayModel):
    challenge_begin_time: Optional[str] = None
    challenge_biz_no: Optional[str] = None
    challenge_prize_id: Optional[str] = None
    open_id: Optional[str] = None
    reward_prize: Optional[str] = None
    user_id: Optional[str] = None
