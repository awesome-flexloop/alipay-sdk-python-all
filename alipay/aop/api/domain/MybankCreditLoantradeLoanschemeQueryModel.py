#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeLoanschemeQueryModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    biz: Optional[str] = None
    biz_no: Optional[str] = None
    entity_code: Optional[str] = None
    entity_name: Optional[str] = None
    entity_type: Optional[str] = None
    loan_policy_code: Optional[str] = None
    out_uni_code: Optional[str] = None
    sale_pd_code: Optional[str] = None
    scen: Optional[str] = None
