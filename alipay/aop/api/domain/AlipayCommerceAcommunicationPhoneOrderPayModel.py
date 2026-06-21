#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationPhoneOrderPayModel(AlipayModel):
    face: Optional[str] = None
    mobile: Optional[str] = None
    out_biz_no: Optional[str] = None
    price_ceiling: Optional[str] = None
    related_biz_no: Optional[str] = None
    scene: Optional[str] = None
    start_time: Optional[str] = None
    step_count: Optional[str] = None
    step_number: Optional[str] = None
    sub_source: Optional[str] = None
