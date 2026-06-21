#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CouponActivityContentVO import CouponActivityContentVO
from alipay.aop.api.domain.CustomActivityContentVO import CustomActivityContentVO
from alipay.aop.api.domain.GoodsActivityContentVO import GoodsActivityContentVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupActivityDetailVO(AlipayModel):
    biz_type: Optional[str] = None
    client_position: Optional[str] = None
    coupon_content: Optional[CouponActivityContentVO] = None
    custom_content: Optional[CustomActivityContentVO] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    goods_content: Optional[GoodsActivityContentVO] = None
    group_activity_id: Optional[str] = None
    group_ids: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
