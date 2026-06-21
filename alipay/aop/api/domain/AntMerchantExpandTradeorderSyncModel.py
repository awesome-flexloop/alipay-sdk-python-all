#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemOrder import ItemOrder
from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.OutDiscountInfo import OutDiscountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandTradeorderSyncModel(AlipayModel):
    amount: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    item_order_list: Optional[List[ItemOrder]] = None
    memo: Optional[str] = None
    merchant_subsidy_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    out_discount_infos: Optional[List[OutDiscountInfo]] = None
    partner_id: Optional[str] = None
    partner_subsidy_amount: Optional[str] = None
    real_amount: Optional[str] = None
    seller_id: Optional[str] = None
    shop_id: Optional[str] = None
    trade_no: Optional[str] = None
