#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransAacollectPayorderCreateModel(AlipayModel):
    batch_no: Optional[str] = None
    batch_token: Optional[str] = None
    ext_param: Optional[str] = None
    pay_amount: Optional[str] = None
    payer_user_id: Optional[str] = None
    source: Optional[str] = None
