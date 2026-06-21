#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialGiftStockQueryModel(AlipayModel):
    entity_list: Optional[str] = None
    mid: Optional[str] = None
    sku_id: Optional[str] = None
