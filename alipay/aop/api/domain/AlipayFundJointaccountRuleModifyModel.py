#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AuthorizedRuleDTO import AuthorizedRuleDTO
from alipay.aop.api.domain.JointAccountQuotaDTO import JointAccountQuotaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountRuleModifyModel(AlipayModel):
    account_id: Optional[str] = None
    account_name: Optional[str] = None
    account_quota: Optional[List[JointAccountQuotaDTO]] = None
    agreement_no: Optional[str] = None
    authorized_rule: Optional[AuthorizedRuleDTO] = None
    biz_scene: Optional[str] = None
    product_code: Optional[str] = None
