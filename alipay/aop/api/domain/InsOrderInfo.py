#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOrderInfo(AlipayModel):
    biz_data: Optional[str] = None
    order_accept_time: Optional[str] = None
    order_actual_fee: Optional[str] = None
    order_expected_time: Optional[str] = None
    order_finish_time: Optional[str] = None
    order_no: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
