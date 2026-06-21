#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BasicBizOrderLineDTO(AlipayModel):
    ar_no: Optional[str] = None
    audit_memo: Optional[str] = None
    fulfil_product_code: Optional[str] = None
    order_line_state: Optional[str] = None
    pd_open_no: Optional[str] = None
    permission_set_code: Optional[str] = None
    permission_set_open_no: Optional[str] = None
    purchaser: Optional[str] = None
    purchaser_type: Optional[str] = None
    sales_product_code: Optional[str] = None
