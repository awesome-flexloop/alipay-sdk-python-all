#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OrderGoodsInfo import OrderGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceExtOrderchangeSyncModel(AlipayModel):
    app_code: Optional[str] = None
    city_code: Optional[str] = None
    ext_info: Optional[str] = None
    goods_info_list: Optional[OrderGoodsInfo] = None
    industry_type: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_update_time: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    status: Optional[str] = None
    target_url: Optional[str] = None
    template_id: Optional[str] = None
    user_id: Optional[str] = None
