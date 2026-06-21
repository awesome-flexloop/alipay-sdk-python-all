#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialGiftStockUploadModel(AlipayModel):
    entity_list: Optional[str] = None
    idempotent_no: Optional[str] = None
    mid: Optional[str] = None
    sku_id: Optional[str] = None
