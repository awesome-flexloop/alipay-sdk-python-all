#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowSpdbSpecParams import FreightFlowSpdbSpecParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowParentaccountQueryModel(AlipayModel):
    account_card_no: Optional[str] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    mybank_scene_code: Optional[str] = None
    partner_id: Optional[str] = None
    spdb_spec_params: Optional[FreightFlowSpdbSpecParams] = None
