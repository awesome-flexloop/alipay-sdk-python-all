#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarPromoVoucherVerifyModel(AlipayModel):
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    sms_code: Optional[str] = None
