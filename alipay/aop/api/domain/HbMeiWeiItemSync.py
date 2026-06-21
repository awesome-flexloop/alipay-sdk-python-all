#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HbMeiWeiItemSync(AlipayModel):
    amount_rights: Optional[str] = None
    biz_item_id: Optional[str] = None
    inventory: Optional[str] = None
    price: Optional[str] = None
    sale_count: Optional[str] = None
    status: Optional[str] = None
    uv_count: Optional[str] = None
