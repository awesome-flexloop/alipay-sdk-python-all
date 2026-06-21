#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcpromoVoucherList(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    available_city_list: Optional[str] = None
    available_shop_ids: Optional[str] = None
    biz_tag: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    customer_service_mobile: Optional[str] = None
    customer_service_url: Optional[str] = None
    on_get_coupon_fail: Optional[str] = None
    on_get_coupon_success: Optional[str] = None
    on_get_coupon_url: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    sender_merchant_id: Optional[str] = None
    total_num: Optional[str] = None
    type: Optional[str] = None
    voucher_comment: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_detail_images: Optional[str] = None
    voucher_image: Optional[str] = None
    voucher_rule: Optional[str] = None
