#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowParticipantInfo import FreightFlowParticipantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowAuthorizetransferApplyModel(AlipayModel):
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    biz_no: Optional[str] = None
    currency: Optional[str] = None
    logistics_code: Optional[str] = None
    memo: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    mybank_scene_code: Optional[str] = None
    partner_id: Optional[str] = None
    payee_participant: Optional[FreightFlowParticipantInfo] = None
    payer_participant: Optional[FreightFlowParticipantInfo] = None
    request_time: Optional[str] = None
    sub_function: Optional[str] = None
