#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetBomAttribute import AssetBomAttribute
from alipay.aop.api.domain.AssetBomItem import AssetBomItem
from alipay.aop.api.domain.AssetItemVersion import AssetItemVersion
from alipay.aop.api.domain.AssetStandard import AssetStandard
from alipay.aop.api.domain.AssetSupplyDetail import AssetSupplyDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetBom(AlipayModel):
    asset_sub_type: Optional[str] = None
    attributes: Optional[List[AssetBomAttribute]] = None
    biz_type: Optional[str] = None
    bom_items: Optional[List[AssetBomItem]] = None
    effect_img: Optional[str] = None
    include_qrcode: Optional[str] = None
    include_sn: Optional[str] = None
    is_suite: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_type: Optional[str] = None
    release_status: Optional[str] = None
    request_id: Optional[str] = None
    status: Optional[str] = None
    std: Optional[AssetStandard] = None
    supply_details: Optional[List[AssetSupplyDetail]] = None
    version_info_list: Optional[List[AssetItemVersion]] = None
