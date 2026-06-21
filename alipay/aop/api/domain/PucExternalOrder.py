#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PucRoyaltyDetailInfo import PucRoyaltyDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PucExternalOrder(AlipayModel):
    address: Optional[str] = None
    amount: Optional[str] = None
    bill_date: Optional[str] = None
    billkey: Optional[str] = None
    biz_type: Optional[str] = None
    business_param: Optional[str] = None
    charge_inst: Optional[str] = None
    contract_no: Optional[str] = None
    extra_settle_entity_id: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    royalty_parameters: Optional[List[PucRoyaltyDetailInfo]] = None
    sub_biz_type: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
