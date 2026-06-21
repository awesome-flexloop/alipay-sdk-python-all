#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountLogListDTO(AlipayModel):
    action_type: Optional[str] = None
    balance: Optional[str] = None
    currency: Optional[str] = None
    out_biz_no: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_time: Optional[str] = None
