#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishMaterialBindingInfo import KbdishMaterialBindingInfo
from alipay.aop.api.domain.KbdishPracticeInfo import KbdishPracticeInfo
from alipay.aop.api.domain.KbdishPropertyInfo import KbdishPropertyInfo
from alipay.aop.api.domain.KbdishSkuInfo import KbdishSkuInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishInfo(AlipayModel):
    catetory_big_id: Optional[str] = None
    catetory_small_id: Optional[str] = None
    create_user: Optional[str] = None
    cur_price_flag: Optional[str] = None
    default_in_carts: Optional[str] = None
    default_in_carts_detail: Optional[str] = None
    dish_cuisine: Optional[str] = None
    dish_detail_img_list: Optional[str] = None
    dish_id: Optional[str] = None
    dish_img: Optional[str] = None
    dish_name: Optional[str] = None
    dish_practice_list: Optional[List[KbdishPracticeInfo]] = None
    dish_sku_list: Optional[List[KbdishSkuInfo]] = None
    dish_version: Optional[str] = None
    en_remember_code: Optional[str] = None
    ext_content: Optional[str] = None
    goods_id: Optional[str] = None
    material_binding_info_list: Optional[List[KbdishMaterialBindingInfo]] = None
    merchant_id: Optional[str] = None
    min_serving: Optional[str] = None
    mini_add_num: Optional[str] = None
    nb_remember_code: Optional[str] = None
    not_count_threshold: Optional[str] = None
    out_dish_id: Optional[str] = None
    property_info_list: Optional[List[KbdishPropertyInfo]] = None
    remarks: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    tags: Optional[str] = None
    type_big: Optional[str] = None
    type_small: Optional[str] = None
    unit_id: Optional[str] = None
    update_user: Optional[str] = None
