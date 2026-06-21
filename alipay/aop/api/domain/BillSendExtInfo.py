#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillSendExtInfo(AlipayModel):
    ext_school_id: Optional[str] = None
    order_pay_type: Optional[str] = None
    royalty_amount: Optional[str] = None
    school_name: Optional[str] = None
    trans_in_pid: Optional[str] = None
