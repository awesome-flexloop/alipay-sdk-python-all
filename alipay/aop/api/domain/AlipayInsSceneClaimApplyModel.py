#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsClaimPolicy import InsClaimPolicy
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimApplyModel(AlipayModel):
    accident_address: Optional[str] = None
    accident_desc: Optional[str] = None
    accident_time: Optional[str] = None
    beneficiary: Optional[InsPerson] = None
    bill_title: Optional[str] = None
    biz_data: Optional[str] = None
    claim_fee: Optional[str] = None
    claim_policy_list: Optional[List[InsClaimPolicy]] = None
    out_biz_no: Optional[str] = None
    out_request_no: Optional[str] = None
    prod_code: Optional[str] = None
    reporter: Optional[InsPerson] = None
