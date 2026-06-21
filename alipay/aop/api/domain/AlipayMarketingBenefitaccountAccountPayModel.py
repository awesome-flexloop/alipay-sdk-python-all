#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBenefitaccountAccountPayModel(AlipayModel):
    amount: Optional[str] = None
    benefit_account_no: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_no: Optional[str] = None
    extend_info: Optional[str] = None
    fund_principal: Optional[str] = None
    fund_provider: Optional[str] = None
    fund_user_id: Optional[str] = None
    other_pay: Optional[str] = None
    other_pay_fund_user_id: Optional[str] = None
    publisher_user_id: Optional[str] = None
    recharge_type: Optional[str] = None
    redirect_url: Optional[str] = None
