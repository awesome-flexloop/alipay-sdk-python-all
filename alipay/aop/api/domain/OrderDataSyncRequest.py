#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeductionPlanDataSyncRequest import DeductionPlanDataSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDataSyncRequest(AlipayModel):
    biz_id: Optional[str] = None
    cancel_type: Optional[str] = None
    card_name: Optional[str] = None
    card_version: Optional[str] = None
    channel_type: Optional[str] = None
    count_unit: Optional[str] = None
    create_time: Optional[str] = None
    deduction_plan_list: Optional[List[DeductionPlanDataSyncRequest]] = None
    detail_url: Optional[str] = None
    env: Optional[str] = None
    expired_end_time: Optional[str] = None
    expired_start_time: Optional[str] = None
    isv_pid: Optional[str] = None
    item_code: Optional[str] = None
    kabao_id: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    mini_app_id: Optional[str] = None
    open_id: Optional[str] = None
    order_no: Optional[str] = None
    order_shop_id: Optional[str] = None
    out_order_no: Optional[str] = None
    refund_price: Optional[str] = None
    refund_time: Optional[str] = None
    remain_count: Optional[str] = None
    smid: Optional[str] = None
    solution_type: Optional[str] = None
    status: Optional[str] = None
    total_count: Optional[str] = None
    total_original_price: Optional[str] = None
    total_sale_price: Optional[str] = None
    update_time: Optional[str] = None
    user_id: Optional[str] = None
