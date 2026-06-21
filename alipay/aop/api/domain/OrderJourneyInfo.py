#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.OrderJourneyElement import OrderJourneyElement
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderJourneyInfo(AlipayModel):
    action: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    journey_create_time: Optional[str] = None
    journey_desc: Optional[str] = None
    journey_elements: Optional[List[OrderJourneyElement]] = None
    journey_index: Optional[str] = None
    journey_modify_time: Optional[str] = None
    merchant_journey_no: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    sub_type: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
