#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetReverseItemDetail(AlipayModel):
    count: Optional[str] = None
    item_id: Optional[str] = None
    sn_records: Optional[str] = None
