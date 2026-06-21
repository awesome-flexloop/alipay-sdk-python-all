#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserOwnedAsset(AlipayModel):
    owned_sku_asset_num: Optional[str] = None
    sku_id: Optional[str] = None
    sku_name: Optional[str] = None
