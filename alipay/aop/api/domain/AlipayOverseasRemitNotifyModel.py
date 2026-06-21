#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Money import Money
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitNotifyModel(AlipayModel):
    additional_beneficiary_details: Optional[str] = None
    beneficiary_agent_id: Optional[str] = None
    compliance_result: Optional[str] = None
    instructed_amount_type: Optional[str] = None
    pass_through_info: Optional[str] = None
    payer_agent_id: Optional[str] = None
    transfer_from_amount: Optional[Money] = None
    transfer_id: Optional[str] = None
    transfer_quote: Optional[str] = None
    transfer_request_id: Optional[str] = None
    transfer_result: Optional[str] = None
    transfer_time: Optional[str] = None
    transfer_to_amount: Optional[Money] = None
