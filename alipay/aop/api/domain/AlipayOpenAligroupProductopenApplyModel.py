#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApplyBusinessPropertyDTO import ApplyBusinessPropertyDTO
from alipay.aop.api.domain.ApplyOrderLineDTO import ApplyOrderLineDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAligroupProductopenApplyModel(AlipayModel):
    business_properties: Optional[ApplyBusinessPropertyDTO] = None
    channel_code: Optional[str] = None
    ctu_event_property: Optional[str] = None
    order_lines: Optional[List[ApplyOrderLineDTO]] = None
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
