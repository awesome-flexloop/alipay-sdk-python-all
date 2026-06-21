#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistSrcfgestagelendOutordermappingSyncModel(AlipayModel):
    credit_apply_no: Optional[str] = None
    ip_id: Optional[str] = None
    out_order_no: Optional[str] = None
    prod_code: Optional[str] = None
