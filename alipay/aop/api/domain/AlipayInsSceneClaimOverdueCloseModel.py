#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsPayEntryDTO import InsPayEntryDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimOverdueCloseModel(AlipayModel):
    claim_no: Optional[str] = None
    out_order_id: Optional[str] = None
    overdue_no: Optional[str] = None
    partner_org_id: Optional[str] = None
    pay_entry_dto: Optional[InsPayEntryDTO] = None
    pay_entry_dto_list: Optional[List[InsPayEntryDTO]] = None
    policy_no: Optional[str] = None
    product_plan_id: Optional[str] = None
