#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishPackagesDetailInfo import KbdishPackagesDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishSkuInfo(AlipayModel):
    box_price: Optional[str] = None
    dish_id: Optional[str] = None
    dish_packages_detail_list: Optional[List[KbdishPackagesDetailInfo]] = None
    goods_sku_id: Optional[str] = None
    member_price: Optional[str] = None
    out_sku_id: Optional[str] = None
    sell_price: Optional[str] = None
    sku_ext_content: Optional[str] = None
    sku_id: Optional[str] = None
    sku_sort: Optional[str] = None
    spec_code_01: Optional[str] = None
    spec_code_02: Optional[str] = None
    spec_code_03: Optional[str] = None
    spec_code_04: Optional[str] = None
    spec_code_05: Optional[str] = None
    status: Optional[str] = None
