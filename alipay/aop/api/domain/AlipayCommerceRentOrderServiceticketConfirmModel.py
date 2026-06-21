#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderServiceticketConfirmModel(AlipayModel):
    additional_description: Optional[str] = None
    operation_type: Optional[str] = None
    reason_code: Optional[str] = None
    service_ticket_id: Optional[str] = None
