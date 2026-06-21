#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetApplyOrderCancelInfo(AlipayModel):
    apply_order_id: Optional[str] = None
    assign_item_ids: Optional[str] = None
