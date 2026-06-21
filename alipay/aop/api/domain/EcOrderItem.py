#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcOrderItem(AlipayModel):
    account_id: Optional[str] = None
    biz_out_no: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    open_id: Optional[str] = None
    order_content: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    partner_id: Optional[str] = None
    pay_no: Optional[str] = None
    user_id: Optional[str] = None
