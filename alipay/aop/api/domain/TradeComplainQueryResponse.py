#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeComplainQueryResponse(AlipayModel):
    complain_event_id: Optional[str] = None
    complain_reason: Optional[str] = None
    content: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_finished: Optional[str] = None
    gmt_modified: Optional[str] = None
    images: Optional[str] = None
    leaf_category_name: Optional[str] = None
    merchant_order_no: Optional[str] = None
    phone_no: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
    trade_no: Optional[str] = None
