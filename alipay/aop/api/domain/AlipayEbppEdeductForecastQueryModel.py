#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEdeductForecastQueryModel(AlipayModel):
    batch_order_amount: Optional[str] = None
    batch_order_counts: Optional[str] = None
    biz_type: Optional[str] = None
    charge_inst: Optional[str] = None
    chargeoff_inst: Optional[str] = None
    deduct_date: Optional[str] = None
    sub_biz_type: Optional[str] = None
