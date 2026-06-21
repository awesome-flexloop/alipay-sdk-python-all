#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ZmEpAePrepayExtParam import ZmEpAePrepayExtParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAeprepayOrderSendModel(AlipayModel):
    ext_param: Optional[ZmEpAePrepayExtParam] = None
    order_amount: Optional[str] = None
    order_currency: Optional[str] = None
    order_time_millis: Optional[str] = None
    reference_code: Optional[str] = None
    seller_login_id: Optional[str] = None
    stage: Optional[str] = None
