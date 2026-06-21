#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PosCookDishCateModel import PosCookDishCateModel
from alipay.aop.api.domain.PosCookDishQryDetailModel import PosCookDishQryDetailModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosCookDishQryModel(AlipayModel):
    cate_list: Optional[List[PosCookDishCateModel]] = None
    dish_list: Optional[List[PosCookDishQryDetailModel]] = None
