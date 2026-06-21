#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LotteryPresent(AlipayModel):
    alipay_user_id: Optional[str] = None
    lottery_type_name: Optional[str] = None
    present_date: Optional[str] = None
    present_id: Optional[str] = None
    stake_count: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    sweety_words: Optional[str] = None
    win_fee: Optional[str] = None
