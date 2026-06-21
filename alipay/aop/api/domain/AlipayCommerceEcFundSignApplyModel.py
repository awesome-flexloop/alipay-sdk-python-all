#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FundConstraints import FundConstraints
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcFundSignApplyModel(AlipayModel):
    account_type: Optional[str] = None
    enterprise_id: Optional[str] = None
    fund_account_type: Optional[str] = None
    fund_constraint: Optional[FundConstraints] = None
    fund_source: Optional[str] = None
    identity_verify: Optional[str] = None
    sign_terminal: Optional[str] = None
    signer_category: Optional[str] = None
    specified_bank_card_no: Optional[str] = None
    use_creator_alipay_account: Optional[str] = None
