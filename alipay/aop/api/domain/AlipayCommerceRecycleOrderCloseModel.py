#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleSubOrderCloseVO import RecycleSubOrderCloseVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleOrderCloseModel(AlipayModel):
    close_reason: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    sub_order_close_list: Optional[List[RecycleSubOrderCloseVO]] = None
    user_id: Optional[str] = None
