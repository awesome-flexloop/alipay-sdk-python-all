#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemStockUpdateByIsvItemIdParam import ItemStockUpdateByIsvItemIdParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemstockByisvitemidModifyModel(AlipayModel):
    clear_isv_item_id_list: Optional[str] = None
    isv_store_code: Optional[str] = None
    item_stock_list: Optional[List[ItemStockUpdateByIsvItemIdParam]] = None
