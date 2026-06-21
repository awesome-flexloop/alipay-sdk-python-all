#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetInfoItem(AlipayModel):
    assign_item_id: Optional[str] = None
    batch_no: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_no: Optional[str] = None
    sub_type: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None
