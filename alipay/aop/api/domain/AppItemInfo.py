#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemInfo(AlipayModel):
    item_id: Optional[str] = None
    item_use_type: Optional[str] = None
    mini_app_id: Optional[str] = None
    out_item_id: Optional[str] = None
