#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishEstimatedInfo(AlipayModel):
    ds_id: Optional[str] = None
    ds_type: Optional[str] = None
    inventory: Optional[str] = None
    out_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    update_user: Optional[str] = None
