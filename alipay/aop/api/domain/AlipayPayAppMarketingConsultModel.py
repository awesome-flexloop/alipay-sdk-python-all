#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppMarketingConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    blind_mobile: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    confused_mobile_list: Optional[str] = None
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    encrypted_mobile: Optional[str] = None
    goods_detail: Optional[List[GoodsDetail]] = None
    history_alipay_trade_no: Optional[str] = None
    merchant_user_id: Optional[str] = None
    mobile: Optional[str] = None
    need_query_anti_rank: Optional[str] = None
    need_query_marketing_rank: Optional[str] = None
    need_return_tag: Optional[str] = None
    open_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    partner_id: Optional[str] = None
    proconsult_scene: Optional[str] = None
    product_code: Optional[str] = None
    promo_params: Optional[str] = None
    seller_id: Optional[str] = None
    total_amount: Optional[str] = None
    undiscountable_amount: Optional[str] = None
    user_id: Optional[str] = None
