#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowSpdbSpecParams import FreightFlowSpdbSpecParams
from alipay.aop.api.domain.FreightFlowSubAccountOwnerInfo import FreightFlowSubAccountOwnerInfo
from alipay.aop.api.domain.FreigtFlowAccount import FreigtFlowAccount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowSubaccountCreateModel(AlipayModel):
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    mybank_scene_code: Optional[str] = None
    mybank_scene_type: Optional[str] = None
    mybank_sub_scene: Optional[str] = None
    out_trade_no: Optional[str] = None
    out_user_id: Optional[str] = None
    out_user_name: Optional[str] = None
    parent_info: Optional[FreigtFlowAccount] = None
    partner_id: Optional[str] = None
    spdb_spec_params: Optional[FreightFlowSpdbSpecParams] = None
    sub_account_owner_info: Optional[FreightFlowSubAccountOwnerInfo] = None
