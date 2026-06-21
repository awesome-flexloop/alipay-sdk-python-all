#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FreightFlowOppositeAccountInfo import FreightFlowOppositeAccountInfo
from alipay.aop.api.domain.FreigtFlowAuthAccount import FreigtFlowAuthAccount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowAccountauthApplyModel(AlipayModel):
    apply_request_no: Optional[str] = None
    authorizee_info: Optional[FreigtFlowAuthAccount] = None
    authorizer_info: Optional[FreigtFlowAuthAccount] = None
    expiration_time: Optional[str] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    mybank_scene_code: Optional[str] = None
    opposite_account_info: Optional[List[FreightFlowOppositeAccountInfo]] = None
    partner_id: Optional[str] = None
