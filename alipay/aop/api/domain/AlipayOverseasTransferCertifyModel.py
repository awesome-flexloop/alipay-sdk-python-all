#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Money import Money
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTransferCertifyModel(AlipayModel):
    beneficiary: Optional[str] = None
    beneficiary_agent_id: Optional[str] = None
    beneficiary_receipt_method: Optional[str] = None
    biz_scene_type: Optional[str] = None
    instructed_amount_type: Optional[str] = None
    pass_through_info: Optional[str] = None
    payer: Optional[str] = None
    payer_agent_id: Optional[str] = None
    sub_transfer_purpose: Optional[str] = None
    transfer_from_amount: Optional[Money] = None
    transfer_from_region: Optional[str] = None
    transfer_purpose: Optional[str] = None
    transfer_to_amount: Optional[Money] = None
    transfer_to_region: Optional[str] = None
