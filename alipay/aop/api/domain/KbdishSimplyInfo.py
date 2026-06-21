#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishGroupSimplifyInfo import KbdishGroupSimplifyInfo
from alipay.aop.api.domain.KbdishMaterialSimplifyInfo import KbdishMaterialSimplifyInfo
from alipay.aop.api.domain.KbdishPropertySimplifyInfo import KbdishPropertySimplifyInfo
from alipay.aop.api.domain.KbdishSkuSimplifyInfo import KbdishSkuSimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishSimplyInfo(AlipayModel):
    add_remark: Optional[str] = None
    catetory_name: Optional[str] = None
    catetory_sort: Optional[str] = None
    dish_name: Optional[str] = None
    dmg_img: Optional[str] = None
    group_list: Optional[List[KbdishGroupSimplifyInfo]] = None
    material_group_list: Optional[List[KbdishMaterialSimplifyInfo]] = None
    min_serving: Optional[str] = None
    out_dish_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    property_list: Optional[List[KbdishPropertySimplifyInfo]] = None
    remarks: Optional[str] = None
    shop_id: Optional[str] = None
    sku_list: Optional[List[KbdishSkuSimplifyInfo]] = None
    status: Optional[str] = None
    sub_name: Optional[str] = None
    tags: Optional[str] = None
    type_big: Optional[str] = None
    unit: Optional[str] = None
