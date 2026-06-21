#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShieldDishList import ShieldDishList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiQualityTestShieldOrderCreateModel(AlipayModel):
    action_name: Optional[str] = None
    batch_no: Optional[str] = None
    cook_id: Optional[str] = None
    dish_list: Optional[List[ShieldDishList]] = None
    ext_infos: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_style: Optional[str] = None
    shop_id: Optional[str] = None
    table_no: Optional[str] = None
