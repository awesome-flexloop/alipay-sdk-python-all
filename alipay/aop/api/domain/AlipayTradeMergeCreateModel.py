#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderDetail import OrderDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeMergeCreateModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    op_app_id: Optional[str] = None
    order_details: Optional[List[OrderDetail]] = None
    out_merge_no: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
