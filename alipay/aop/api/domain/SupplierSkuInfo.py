#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SupplierItemAttrField import SupplierItemAttrField
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SupplierSkuInfo(AlipayModel):
    attr_collect: Optional[List[SupplierItemAttrField]] = None
    bar_code: Optional[str] = None
    batch_mgmt_flag: Optional[str] = None
    brand_code: Optional[str] = None
    brand_name: Optional[str] = None
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    fragile_flag: Optional[str] = None
    hazardous_flag: Optional[str] = None
    item_code: Optional[str] = None
    item_listing_channels: Optional[str] = None
    item_name: Optional[str] = None
    item_type: Optional[str] = None
    liquid_flag: Optional[str] = None
    lockup_lifecycle: Optional[str] = None
    reject_lifecycle: Optional[str] = None
    shelf_life: Optional[str] = None
    shelf_life_mgmt_flag: Optional[str] = None
    snmgmt_flag: Optional[str] = None
