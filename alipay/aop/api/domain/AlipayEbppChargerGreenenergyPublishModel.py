#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ChargeOrderInfo import ChargeOrderInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppChargerGreenenergyPublishModel(AlipayModel):
    charge_order_info: Optional[ChargeOrderInfo] = None
    charge_power: Optional[str] = None
    openid: Optional[str] = None
    operator_id: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_mode: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
