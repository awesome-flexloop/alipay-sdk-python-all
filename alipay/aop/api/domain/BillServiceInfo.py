#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillServiceInfo(AlipayModel):
    address: Optional[str] = None
    billkey_type: Optional[str] = None
    cipher_billkey: Optional[str] = None
    current_ladder: Optional[str] = None
    end_time: Optional[str] = None
    out_biz_id: Optional[str] = None
