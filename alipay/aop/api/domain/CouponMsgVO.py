#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CouponMsgVO(AlipayModel):
    activity_id: Optional[str] = None
    activity_id_list: Optional[str] = None
    image_id: Optional[str] = None
    long_introduce_text: Optional[str] = None
    multi_coupon: Optional[str] = None
    short_introduce_text_list: Optional[str] = None
    title: Optional[str] = None
