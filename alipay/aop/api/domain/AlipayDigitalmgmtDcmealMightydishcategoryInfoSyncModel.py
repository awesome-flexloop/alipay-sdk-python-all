#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DcmealDishCategoryDetail import DcmealDishCategoryDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtDcmealMightydishcategoryInfoSyncModel(AlipayModel):
    dish_category_list: Optional[List[DcmealDishCategoryDetail]] = None
