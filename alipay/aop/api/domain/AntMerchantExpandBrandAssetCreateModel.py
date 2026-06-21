#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandBrandAssetCreateModel(AlipayModel):
    asset_ids: Optional[str] = None
    asset_type: Optional[str] = None
    brand_id: Optional[str] = None
    carrier_id: Optional[str] = None
