#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WaybillItemVO(AlipayModel):
    app_item_code: Optional[str] = None
    item_name: Optional[str] = None
    quantity_item: Optional[str] = None
