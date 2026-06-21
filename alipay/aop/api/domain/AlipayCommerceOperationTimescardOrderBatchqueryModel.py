#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTimescardOrderBatchqueryModel(AlipayModel):
    item_id: Optional[str] = None
    open_id: Optional[str] = None
    order_time_end: Optional[str] = None
    order_time_start: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    scene_code: Optional[str] = None
    user_id: Optional[str] = None
