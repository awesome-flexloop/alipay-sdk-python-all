#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Money import Money
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitReverseNotifyModel(AlipayModel):
    pass_through_info: Optional[str] = None
    reverse_from_amount: Optional[Money] = None
    reverse_id: Optional[str] = None
    reverse_quote: Optional[str] = None
    reverse_reason: Optional[str] = None
    reverse_reason_message: Optional[str] = None
    reverse_request_id: Optional[str] = None
    reverse_result: Optional[str] = None
    reverse_time: Optional[str] = None
    reverse_to_amount: Optional[Money] = None
    transfer_request_id: Optional[str] = None
