#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AxfCardBindInfo import AxfCardBindInfo
from alipay.aop.api.domain.AxfOrderMemoInfo import AxfOrderMemoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardOrderBatchQueryResponse(AlipayModel):
    aftersales_id: Optional[str] = None
    aftersales_status: Optional[str] = None
    available_amount: Optional[str] = None
    axf_card_bind_info: Optional[AxfCardBindInfo] = None
    axf_order_memo_info: Optional[AxfOrderMemoInfo] = None
    cancel_type: Optional[str] = None
    cancelled_cash: Optional[str] = None
    card_id: Optional[str] = None
    card_status: Optional[str] = None
    card_template_id: Optional[str] = None
    card_type: Optional[str] = None
    create_date: Optional[str] = None
    damages_rate: Optional[str] = None
    damages_type: Optional[str] = None
    discount_cash: Optional[str] = None
    discount_plan_cash: Optional[str] = None
    discount_refund_cash: Optional[str] = None
    funding_model: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_expired: Optional[str] = None
    merchant_pid: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_id: Optional[str] = None
    order_scene: Optional[str] = None
    origin_price_total: Optional[str] = None
    out_order_no: Optional[str] = None
    penalty_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_cash: Optional[str] = None
    refund_time: Optional[str] = None
    remain_amount: Optional[str] = None
    remain_count: Optional[str] = None
    sale_price_total: Optional[str] = None
    sell_rel_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
    total_count: Optional[str] = None
    trade_no: Optional[str] = None
    usable_cash: Optional[str] = None
    used_amount: Optional[str] = None
    used_cash: Optional[str] = None
    used_count: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    user_phone: Optional[str] = None
