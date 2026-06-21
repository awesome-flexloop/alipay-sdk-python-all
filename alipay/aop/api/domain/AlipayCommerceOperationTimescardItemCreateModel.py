#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ItemCreateExtInfo import ItemCreateExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationTimescardItemCreateModel(AlipayModel):
    desc: Optional[str] = None
    end_date: Optional[str] = None
    ext_info: Optional[ItemCreateExtInfo] = None
    isv_partner_id: Optional[str] = None
    logo: Optional[str] = None
    original_price: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    price: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    start_date: Optional[str] = None
    times: Optional[str] = None
    title: Optional[str] = None
