#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetBomItem import AssetBomItem
from alipay.aop.api.domain.AssetFileInfo import AssetFileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetItemVersion(AlipayModel):
    bom_items: Optional[List[AssetBomItem]] = None
    design_img: Optional[List[AssetFileInfo]] = None
    effect_img: Optional[List[AssetFileInfo]] = None
    item_version: Optional[str] = None
    status: Optional[str] = None
