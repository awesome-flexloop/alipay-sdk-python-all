#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLotteryPresentSendModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    lottery_type_id: Optional[str] = None
    out_order_no: Optional[str] = None
    stake_count: Optional[str] = None
    swety_words: Optional[str] = None
