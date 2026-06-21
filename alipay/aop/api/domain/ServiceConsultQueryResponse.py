#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceConsultQueryResponse(AlipayModel):
    consult_event_id: Optional[str] = None
    content: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_finished: Optional[str] = None
    gmt_modified: Optional[str] = None
    images: Optional[str] = None
    merchant_order_no: Optional[str] = None
    phone_no: Optional[str] = None
    question_type: Optional[str] = None
    second_question_type: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
    trade_no: Optional[str] = None
