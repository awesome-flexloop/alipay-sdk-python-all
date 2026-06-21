#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandBrandAssetQueryModel(AlipayModel):
    asset_type: Optional[str] = None
    brand_id: Optional[str] = None
    carrier_id: Optional[str] = None
    confirm: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
