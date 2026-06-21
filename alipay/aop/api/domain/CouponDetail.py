#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CouponUseProduct import CouponUseProduct
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CouponDetail(AlipayModel):
    activity_code: Optional[str] = None
    amount: Optional[str] = None
    coupon_code: Optional[str] = None
    coupon_desc: Optional[str] = None
    coupon_title: Optional[str] = None
    coupon_type: Optional[str] = None
    coupon_use_products: Optional[List[CouponUseProduct]] = None
    discount: Optional[str] = None
    end_time: Optional[str] = None
    purchase_max_num: Optional[str] = None
    purchase_min_num: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    use_threshold: Optional[str] = None
