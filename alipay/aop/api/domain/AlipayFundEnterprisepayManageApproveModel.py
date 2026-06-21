#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IdentityInfo import IdentityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundEnterprisepayManageApproveModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    applicant_info: Optional[IdentityInfo] = None
    approve_info: Optional[IdentityInfo] = None
    biz_scene: Optional[str] = None
    operation: Optional[str] = None
    product_code: Optional[str] = None
