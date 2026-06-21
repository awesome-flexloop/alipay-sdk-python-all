#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillNotifyInfo(AlipayModel):
    address: Optional[str] = None
    bill_amount: Optional[str] = None
    bill_date: Optional[str] = None
    billkey_type: Optional[str] = None
    cipher_billkey: Optional[str] = None
    notify_threshold_amount: Optional[str] = None
    out_biz_id: Optional[str] = None
