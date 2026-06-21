#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CVGoodsInfo(AlipayModel):
    algorithm_id: Optional[str] = None
    big_category: Optional[str] = None
    category: Optional[str] = None
    depth: Optional[str] = None
    gb_code: Optional[str] = None
    goods_name: Optional[str] = None
    height: Optional[str] = None
    img_info: Optional[str] = None
    main_algorithm_id: Optional[str] = None
    package_type: Optional[str] = None
    small_category: Optional[str] = None
    standard_goods: Optional[str] = None
    standard_saleable_goods: Optional[str] = None
    weight_list: Optional[str] = None
    width: Optional[str] = None
