#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowParticipantInfo import FreightFlowParticipantInfo
from alipay.aop.api.domain.FreightFlowSpdbSpecParams import FreightFlowSpdbSpecParams
from alipay.aop.api.domain.FreightFlowWaybillInfo import FreightFlowWaybillInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowTransferApplyModel(AlipayModel):
    amount: Optional[str] = None
    biz_no: Optional[str] = None
    currency: Optional[str] = None
    ext_info: Optional[str] = None
    logistics_code: Optional[str] = None
    memo: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    mybank_scene_code: Optional[str] = None
    partner_id: Optional[str] = None
    payee_participant: Optional[FreightFlowParticipantInfo] = None
    payer_participant: Optional[FreightFlowParticipantInfo] = None
    request_time: Optional[str] = None
    spdb_spec_params: Optional[FreightFlowSpdbSpecParams] = None
    trans_purpose: Optional[str] = None
    waybill_info: Optional[FreightFlowWaybillInfo] = None
