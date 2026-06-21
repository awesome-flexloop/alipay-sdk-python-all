#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InquiryEventInfo import InquiryEventInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOuterorderEventNotifyModel(AlipayModel):
    consult_business: Optional[str] = None
    event_business: Optional[str] = None
    fulfillment_order_id: Optional[str] = None
    partner_order_id: Optional[str] = None
    vedio_event_info: Optional[InquiryEventInfo] = None
