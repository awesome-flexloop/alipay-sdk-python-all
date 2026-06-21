#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceAbility import ServiceAbility
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcServiceOrderBindModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_role_type: Optional[str] = None
    enterprise_id: Optional[str] = None
    related_service_id: Optional[str] = None
    service_ability_info_list: Optional[List[ServiceAbility]] = None
    service_id: Optional[str] = None
