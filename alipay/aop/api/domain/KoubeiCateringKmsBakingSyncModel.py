#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KmsBakingCheckDTO import KmsBakingCheckDTO
from alipay.aop.api.domain.KmsBakingInventoryDTO import KmsBakingInventoryDTO
from alipay.aop.api.domain.KmsBakingPromotionDTO import KmsBakingPromotionDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringKmsBakingSyncModel(AlipayModel):
    action: Optional[str] = None
    check_data: Optional[KmsBakingCheckDTO] = None
    inventory_data: Optional[List[KmsBakingInventoryDTO]] = None
    promotion_data: Optional[List[KmsBakingPromotionDTO]] = None
    shop_id: Optional[str] = None
    type: Optional[str] = None
