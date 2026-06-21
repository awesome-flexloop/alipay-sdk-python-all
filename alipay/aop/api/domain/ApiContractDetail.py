#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApiContractItem import ApiContractItem
from alipay.aop.api.domain.ApiContractParticipant import ApiContractParticipant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApiContractDetail(AlipayModel):
    cancel_date: Optional[str] = None
    complete_date: Optional[str] = None
    contract_items: Optional[List[ApiContractItem]] = None
    contract_no: Optional[str] = None
    contract_status: Optional[str] = None
    contract_sub_status: Optional[str] = None
    effect_date: Optional[str] = None
    invalid_date: Optional[str] = None
    items: Optional[ApiContractItem] = None
    join_history_people: Optional[str] = None
    offer_no: Optional[str] = None
    offer_principal_id: Optional[str] = None
    participants: Optional[List[ApiContractParticipant]] = None
    template_no: Optional[str] = None
