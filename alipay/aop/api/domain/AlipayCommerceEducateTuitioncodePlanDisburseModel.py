#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodePlanDisburseModel(AlipayModel):
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_id: Optional[str] = None
    plan_id: Optional[str] = None
    plan_ids: Optional[str] = None
    smid: Optional[str] = None
    user_id: Optional[str] = None
