#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EduRefundInfo import EduRefundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateBillServiceModifyModel(AlipayModel):
    isv_order_no: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    refund_info: Optional[EduRefundInfo] = None
    source: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
