#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderItemDetail import OrderItemDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppBainaOrderSyncModel(AlipayModel):
    amount: Optional[str] = None
    detail: Optional[str] = None
    detail_flag: Optional[str] = None
    items: Optional[List[OrderItemDetail]] = None
    lm_order_id: Optional[str] = None
    main_flag: Optional[str] = None
    main_lm_order_id: Optional[str] = None
    modified_time: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    out_request_no: Optional[str] = None
    pre_order_status: Optional[str] = None
    user_id: Optional[str] = None
