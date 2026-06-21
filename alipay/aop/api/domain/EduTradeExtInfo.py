#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduTradeExtInfo(AlipayModel):
    course_desc: Optional[str] = None
    course_img_url: Optional[str] = None
    course_name: Optional[str] = None
    course_tag: Optional[str] = None
    origin_price: Optional[str] = None
    out_course_id: Optional[str] = None
    out_shop_id: Optional[str] = None
    price: Optional[str] = None
    shop_img_url: Optional[str] = None
    shop_name: Optional[str] = None
    shop_url: Optional[str] = None
