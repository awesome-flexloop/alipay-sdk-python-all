#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JointAccountBillDetail(AlipayModel):
    amount: Optional[str] = None
    bill_no: Optional[str] = None
    biz_date: Optional[str] = None
    biz_no: Optional[str] = None
    biz_out_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    in_out: Optional[str] = None
    open_id: Optional[str] = None
    title: Optional[str] = None
    user_id: Optional[str] = None
