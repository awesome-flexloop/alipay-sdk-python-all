#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdSpecialAssetListRes(AlipayModel):
    available_unfreeze_amount: Optional[str] = None
    rtb_freeze_order_id: Optional[str] = None
    special_name: Optional[str] = None
    status: Optional[str] = None
