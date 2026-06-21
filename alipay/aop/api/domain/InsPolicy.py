#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsAddressee import InsAddressee
from alipay.aop.api.domain.InsClaim import InsClaim
from alipay.aop.api.domain.InsCoverage import InsCoverage
from alipay.aop.api.domain.InsObject import InsObject
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPolicy(AlipayModel):
    addressee: Optional[InsAddressee] = None
    applicant: Optional[InsPerson] = None
    biz_data: Optional[str] = None
    claims: Optional[List[InsClaim]] = None
    coverages: Optional[List[InsCoverage]] = None
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    ins_objects: Optional[List[InsObject]] = None
    insureds: Optional[List[InsPerson]] = None
    merchant_name: Optional[str] = None
    out_policy_no: Optional[str] = None
    pay_end_time: Optional[str] = None
    pay_to_time: Optional[str] = None
    policy_no: Optional[str] = None
    policy_status: Optional[str] = None
    premium: Optional[str] = None
    prod_name: Optional[str] = None
    sum_insured: Optional[str] = None
    surrender_fee: Optional[str] = None
    surrender_time: Optional[str] = None
