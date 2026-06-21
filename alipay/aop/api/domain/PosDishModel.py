#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PosChooseDishGroupModel import PosChooseDishGroupModel
from alipay.aop.api.domain.PosDishMaterialModel import PosDishMaterialModel
from alipay.aop.api.domain.PosDishPracticeModel import PosDishPracticeModel
from alipay.aop.api.domain.PosFixedDishGroupModel import PosFixedDishGroupModel
from alipay.aop.api.domain.PosSkuModel import PosSkuModel
from alipay.aop.api.domain.PosStallModel import PosStallModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosDishModel(AlipayModel):
    category_big_id: Optional[str] = None
    choose_dish_group_list: Optional[List[PosChooseDishGroupModel]] = None
    cook_id: Optional[str] = None
    create_user: Optional[str] = None
    dish_id: Optional[str] = None
    dish_img: Optional[str] = None
    dish_name: Optional[str] = None
    dish_sku_list: Optional[List[PosSkuModel]] = None
    en_remember_code: Optional[str] = None
    fixed_dish_group_list: Optional[List[PosFixedDishGroupModel]] = None
    making_time: Optional[str] = None
    material_list: Optional[List[PosDishMaterialModel]] = None
    max_copies_per_time: Optional[str] = None
    min_serving: Optional[str] = None
    nb_remember_code: Optional[str] = None
    practice_list: Optional[List[PosDishPracticeModel]] = None
    remarks: Optional[str] = None
    sell_price: Optional[str] = None
    shop_id: Optional[str] = None
    stall_list: Optional[List[PosStallModel]] = None
    status: Optional[str] = None
    sync_type: Optional[str] = None
    tags: Optional[str] = None
    type_big: Optional[str] = None
    type_small: Optional[str] = None
    unit_name: Optional[str] = None
    update_user: Optional[str] = None
