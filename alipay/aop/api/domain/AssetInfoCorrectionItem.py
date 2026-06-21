#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetInfoCorrectionItem(AlipayModel):
    assign_item_id: Optional[str] = None
    change_reason: Optional[str] = None
    change_type: Optional[str] = None
    item_id: Optional[str] = None
    new_asset_value: Optional[str] = None
    new_item_id: Optional[str] = None
    original_asset_value: Optional[str] = None
    original_supplier_id: Optional[str] = None
    request_id: Optional[str] = None
