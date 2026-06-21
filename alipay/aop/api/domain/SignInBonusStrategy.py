#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SignInPrizeConfig import SignInPrizeConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignInBonusStrategy(AlipayModel):
    max_time: Optional[str] = None
    min_time: Optional[str] = None
    prizes: Optional[List[SignInPrizeConfig]] = None
    signin_acc_type: Optional[str] = None
    strategy_type: Optional[str] = None
