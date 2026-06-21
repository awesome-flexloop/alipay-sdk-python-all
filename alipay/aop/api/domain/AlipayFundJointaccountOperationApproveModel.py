#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountOperationApproveModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    approve_scene: Optional[str] = None
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    process_id: Optional[str] = None
    product_code: Optional[str] = None
