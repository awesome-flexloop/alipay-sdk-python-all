#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSkuSyncModel(AlipayModel):
    sku_info: Optional[str] = None
    sku_init: Optional[str] = None
