#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherRec(AlipayModel):
    all_keep_count: Optional[str] = None
    code: Optional[str] = None
    cover: Optional[str] = None
    crowds: Optional[str] = None
    discount: Optional[str] = None
    ext_info: Optional[str] = None
    has_crowd: Optional[str] = None
    is_auto_obtain: Optional[str] = None
    is_mall_voucher: Optional[str] = None
    item_brand_name: Optional[str] = None
    item_gmt_end: Optional[str] = None
    item_gmt_start: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_quantity: Optional[str] = None
    item_sales_mode: Optional[str] = None
    item_sold_quantity: Optional[str] = None
    original_amount: Optional[str] = None
    per_value_amount: Optional[str] = None
    picture_details: Optional[str] = None
    price_mode: Optional[str] = None
    purchase_mode: Optional[str] = None
    send_item_name: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    threshold_amount: Optional[str] = None
    use_condition_amount: Optional[str] = None
    valid_times: Optional[str] = None
    value_amount: Optional[str] = None
    voucher_detail_url: Optional[str] = None
    voucher_logo_url: Optional[str] = None
    voucher_type: Optional[str] = None
