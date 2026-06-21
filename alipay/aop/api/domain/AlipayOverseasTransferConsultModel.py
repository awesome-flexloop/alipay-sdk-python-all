#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Money import Money
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTransferConsultModel(AlipayModel):
    additional_transfer_details: Optional[str] = None
    beneficiary_receipt_method: Optional[str] = None
    biz_scene_type: Optional[str] = None
    pass_through_info: Optional[str] = None
    payer_agent_id: Optional[str] = None
    transfer_to_amount: Optional[Money] = None
