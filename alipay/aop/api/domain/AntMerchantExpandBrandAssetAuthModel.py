#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandBrandAssetAuthModel(AlipayModel):
    asset_ids: Optional[str] = None
    asset_type: Optional[str] = None
    authorize_id: Optional[str] = None
    authorize_type: Optional[str] = None
    brand_id: Optional[str] = None
    carrier_id: Optional[str] = None
    status: Optional[str] = None
