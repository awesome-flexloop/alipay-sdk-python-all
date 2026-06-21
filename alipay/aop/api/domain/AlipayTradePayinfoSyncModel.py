#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtInfoMap import ExtInfoMap
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePayinfoSyncModel(AlipayModel):
    buyer_open_id: Optional[str] = None
    buyer_user_id: Optional[str] = None
    ext_infos: Optional[ExtInfoMap] = None
    merchant_promo_status: Optional[str] = None
    order_amount: Optional[str] = None
    out_trade_no: Optional[str] = None
    sub_goods_order_list: Optional[List[GoodsDetail]] = None
