#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ZmEpAePrepayExtParam import ZmEpAePrepayExtParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAeprepayOrderRefundModel(AlipayModel):
    advance_amount: Optional[str] = None
    advance_currency: Optional[str] = None
    ext_param: Optional[ZmEpAePrepayExtParam] = None
    order_id: Optional[str] = None
    order_time_millis: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_balance_amount: Optional[str] = None
    refund_currency: Optional[str] = None
    refund_time: Optional[str] = None
    seller_login_id: Optional[str] = None
    son_order_id: Optional[str] = None
    sub_out_order_id: Optional[str] = None
