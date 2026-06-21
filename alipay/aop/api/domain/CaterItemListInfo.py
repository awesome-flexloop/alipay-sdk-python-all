#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaterItemListInfo(AlipayModel):
    gmt_modified: Optional[str] = None
    inventory: Optional[str] = None
    item_id: Optional[str] = None
    item_status: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    reject_reason: Optional[str] = None
    subject: Optional[str] = None
    validity_period: Optional[str] = None
