#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GameChallengePrizeVO(AlipayModel):
    challenge_prize_amount: Optional[str] = None
    challenge_prize_id: Optional[str] = None
    challenge_prize_level: Optional[str] = None
    challenge_prize_name: Optional[str] = None
    challenge_prize_unit: Optional[str] = None
