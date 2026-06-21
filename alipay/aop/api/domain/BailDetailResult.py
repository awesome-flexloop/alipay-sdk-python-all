#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BailDetailResult(AlipayModel):
    amount: Optional[str] = None
    bail_type: Optional[str] = None
    balance: Optional[str] = None
    biz_desc: Optional[str] = None
    biz_orig_no: Optional[str] = None
    memo: Optional[str] = None
    trans_dt: Optional[str] = None
    trans_log_id: Optional[str] = None
