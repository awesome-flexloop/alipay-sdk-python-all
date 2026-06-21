#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FsFundInfoForm import FsFundInfoForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBenefitaccountAccountRefundModel(AlipayModel):
    amount: Optional[str] = None
    benefit_account_no: Optional[str] = None
    biz_no: Optional[str] = None
    budget_decrease_type: Optional[str] = None
    fund_infos: Optional[List[FsFundInfoForm]] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    publisher_user_id: Optional[str] = None
    refund_strategy: Optional[str] = None
    verify_id: Optional[str] = None
