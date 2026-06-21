#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarCommercializationRefundConfirmModel(AlipayModel):
    async_request_no: Optional[str] = None
    audit_reason: Optional[str] = None
    audit_status: Optional[str] = None
    order_id: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
