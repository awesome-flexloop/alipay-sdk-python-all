#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GFAOpenAPIParticipantInfo import GFAOpenAPIParticipantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIEventAcceptance(AlipayModel):
    agent_participant: Optional[GFAOpenAPIParticipantInfo] = None
    ar_no: Optional[str] = None
    bill_amount: Optional[str] = None
    currency: Optional[str] = None
    event_code: Optional[str] = None
    gmt_biz_trigger: Optional[str] = None
    high_precision_bill_amount: Optional[str] = None
    nonpayment_amount: Optional[str] = None
    payee_participant: Optional[GFAOpenAPIParticipantInfo] = None
    payer_participant: Optional[GFAOpenAPIParticipantInfo] = None
    properties: Optional[str] = None
    real_amount: Optional[str] = None
    service_amount: Optional[str] = None
    settle_participant: Optional[GFAOpenAPIParticipantInfo] = None
    sign_participant: Optional[GFAOpenAPIParticipantInfo] = None
    system_origin: Optional[str] = None
    tax_amount: Optional[str] = None
    trigger_pattern: Optional[str] = None
