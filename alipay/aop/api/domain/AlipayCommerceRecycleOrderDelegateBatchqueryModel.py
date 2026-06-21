#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderDelegateBatchqueryModel(AlipayModel):
    delegate_type: Optional[str] = None
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    order_status_list: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    recycle_category_list: Optional[str] = None
    user_id: Optional[str] = None
