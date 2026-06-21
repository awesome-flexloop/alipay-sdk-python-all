#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGamecenterCoinPayModel(AlipayModel):
    amt: Optional[str] = None
    app_remark: Optional[str] = None
    bill_no: Optional[str] = None
    open_id: Optional[str] = None
    pay_item: Optional[str] = None
    user_id: Optional[str] = None
