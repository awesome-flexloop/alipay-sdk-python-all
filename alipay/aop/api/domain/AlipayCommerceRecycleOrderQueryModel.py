#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSubOrderQueryVO import RecycleSubOrderQueryVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderQueryModel(AlipayModel):
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    sub_order_query_list: Optional[List[RecycleSubOrderQueryVO]] = None
    user_id: Optional[str] = None
