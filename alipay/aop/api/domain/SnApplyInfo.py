#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SnApplyInfo(AlipayModel):
    apply_id: Optional[str] = None
    content: Optional[str] = None
    gmt_create: Optional[str] = None
    item_id: Optional[str] = None
    sn_count: Optional[str] = None
    status: Optional[str] = None
    supplier_id: Optional[str] = None
