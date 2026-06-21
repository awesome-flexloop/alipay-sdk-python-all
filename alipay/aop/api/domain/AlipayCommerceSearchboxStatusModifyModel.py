#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSearchboxStatusModifyModel(AlipayModel):
    category_id: Optional[str] = None
    client_type: Optional[str] = None
    item_id: Optional[str] = None
    modify_type: Optional[str] = None
    status: Optional[str] = None
