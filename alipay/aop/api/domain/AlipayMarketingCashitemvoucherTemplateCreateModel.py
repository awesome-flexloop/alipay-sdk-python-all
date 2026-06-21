#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCashitemvoucherTemplateCreateModel(AlipayModel):
    amount: Optional[str] = None
    brand_name: Optional[str] = None
    discount: Optional[str] = None
    floor_amount: Optional[str] = None
    fund_account: Optional[str] = None
    goods_ceiling_quantity: Optional[str] = None
    goods_cover_image_id: Optional[str] = None
    goods_detail_image_ids: Optional[str] = None
    goods_id: Optional[str] = None
    goods_info: Optional[str] = None
    goods_name: Optional[str] = None
    goods_origin_price: Optional[str] = None
    notify_uri: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    redirect_uri: Optional[str] = None
    rule_conf: Optional[str] = None
    special_price: Optional[str] = None
    voucher_available_time: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_quantity: Optional[str] = None
    voucher_type: Optional[str] = None
    voucher_valid_period: Optional[str] = None
