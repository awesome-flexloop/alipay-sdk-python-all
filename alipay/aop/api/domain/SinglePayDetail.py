#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SinglePayDetail(AlipayModel):
    alipay_order_no: Optional[str] = None
    amount: Optional[str] = None
    create_time: Optional[str] = None
    modified_time: Optional[str] = None
    pay_url: Optional[str] = None
    receive_open_id: Optional[str] = None
    receive_user_id: Optional[str] = None
    transfer_order_no: Optional[str] = None
    transfer_out_order_no: Optional[str] = None
