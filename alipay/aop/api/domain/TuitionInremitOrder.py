#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Money import Money
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionInremitOrder(AlipayModel):
    alipay_payment_id: Optional[str] = None
    isv_payment_id: Optional[str] = None
    order_created: Optional[str] = None
    order_modified: Optional[str] = None
    order_status: Optional[str] = None
    order_status_desc: Optional[str] = None
    payment_amount: Optional[Money] = None
    payment_item_code: Optional[str] = None
    school_pid: Optional[str] = None
    student_id: Optional[str] = None
