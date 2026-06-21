#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayOrderDTO(AlipayModel):
    actual_total_fee: Optional[str] = None
    in_account_no: Optional[str] = None
    in_account_open_id: Optional[str] = None
    in_account_type: Optional[str] = None
    out_account_no: Optional[str] = None
    out_account_open_id: Optional[str] = None
    out_account_type: Optional[str] = None
    pay_flow_id: Optional[str] = None
    pay_order_id: Optional[str] = None
    pay_status: Optional[str] = None
    pay_time: Optional[str] = None
    pay_type: Optional[str] = None
    total_fee: Optional[str] = None
