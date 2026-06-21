#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCircularRentAuthDetailQueryModel(AlipayModel):
    auth_no: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    operation_id: Optional[str] = None
    operation_type: Optional[str] = None
    order_id: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    query_options: Optional[str] = None
