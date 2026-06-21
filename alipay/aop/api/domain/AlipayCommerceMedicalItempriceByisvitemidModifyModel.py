#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemPriceUpdateByIsvItemIdParam import ItemPriceUpdateByIsvItemIdParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItempriceByisvitemidModifyModel(AlipayModel):
    isv_store_code: Optional[str] = None
    item_price_list: Optional[List[ItemPriceUpdateByIsvItemIdParam]] = None
