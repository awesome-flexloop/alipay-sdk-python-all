#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySalaryAccountlogQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    card_no: Optional[str] = None
    end_time: Optional[str] = None
    merchant_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None
    sign_xml: Optional[str] = None
    start_time: Optional[str] = None
