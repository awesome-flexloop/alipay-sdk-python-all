#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishBaseActivityInfo import KbdishBaseActivityInfo
from alipay.aop.api.domain.KbdishGroupSimplifyInfo import KbdishGroupSimplifyInfo
from alipay.aop.api.domain.KbdishMaterialSimplifyInfo import KbdishMaterialSimplifyInfo
from alipay.aop.api.domain.KbdishPeriodExtendInfo import KbdishPeriodExtendInfo
from alipay.aop.api.domain.KbdishPropertySimplifyInfo import KbdishPropertySimplifyInfo
from alipay.aop.api.domain.KbdishSkuSimplifyInfo import KbdishSkuSimplifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishCreatedishSyncModel(AlipayModel):
    activity_info: Optional[KbdishBaseActivityInfo] = None
    catetory_name: Optional[str] = None
    catetory_sort: Optional[str] = None
    dish_background_img: Optional[str] = None
    dish_detail_img_list: Optional[str] = None
    dmg_img: Optional[str] = None
    group_list: Optional[List[KbdishGroupSimplifyInfo]] = None
    material_group_list: Optional[List[KbdishMaterialSimplifyInfo]] = None
    min_serving: Optional[str] = None
    name: Optional[str] = None
    non_whole_order_discount: Optional[str] = None
    out_dish_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    period: Optional[KbdishPeriodExtendInfo] = None
    property_list: Optional[List[KbdishPropertySimplifyInfo]] = None
    remarks: Optional[str] = None
    shop_id: Optional[str] = None
    sku_list: Optional[List[KbdishSkuSimplifyInfo]] = None
    status: Optional[str] = None
    sub_name: Optional[str] = None
    tags: Optional[str] = None
    type_big: Optional[str] = None
    type_sub: Optional[str] = None
    unit: Optional[str] = None
