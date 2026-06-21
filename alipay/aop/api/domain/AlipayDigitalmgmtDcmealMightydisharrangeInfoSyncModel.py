#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DcmealDishArrangeDetail import DcmealDishArrangeDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtDcmealMightydisharrangeInfoSyncModel(AlipayModel):
    dish_arrange_list: Optional[List[DcmealDishArrangeDetail]] = None
