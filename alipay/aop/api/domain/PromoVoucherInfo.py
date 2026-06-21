#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoVoucherInfo(AlipayModel):
    discount: Optional[str] = None
    is_auto_obtain: Optional[str] = None
    is_mall_voucher: Optional[str] = None
    item_brand_name: Optional[str] = None
    item_gmt_end: Optional[str] = None
    item_gmt_start: Optional[str] = None
    item_id: Optional[str] = None
    item_logo: Optional[str] = None
    item_name: Optional[str] = None
    send_item_name: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    use_condition_amount: Optional[str] = None
    value_amount: Optional[str] = None
    voucher_detail_url: Optional[str] = None
    voucher_type: Optional[str] = None
