#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecordDetail(AlipayModel):
    consume_title: Optional[str] = None
    out_order_no: Optional[str] = None
    trans_amount: Optional[str] = None
    trans_dt: Optional[str] = None
