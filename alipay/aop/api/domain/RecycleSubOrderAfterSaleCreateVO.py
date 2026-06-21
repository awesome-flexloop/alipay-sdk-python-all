#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSubOrderAfterSaleCreateVO(AlipayModel):
    after_sale_reason: Optional[str] = None
    after_sale_type: Optional[str] = None
    sub_order_id: Optional[str] = None
    sub_out_order_id: Optional[str] = None
