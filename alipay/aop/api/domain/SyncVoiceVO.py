#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SyncVoiceVO(AlipayModel):
    amount: Optional[str] = None
    merge_switch: Optional[str] = None
    money_switch: Optional[str] = None
    pay_type: Optional[str] = None
    trade_id: Optional[str] = None
