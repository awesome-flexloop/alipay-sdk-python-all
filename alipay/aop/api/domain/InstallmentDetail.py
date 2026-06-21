#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentDetail(AlipayModel):
    currency: Optional[str] = None
    is_settle: Optional[str] = None
    period: Optional[str] = None
    reduce_interest: Optional[str] = None
    reduce_interest_penalty: Optional[str] = None
    reduce_penalty: Optional[str] = None
    repaid_interest_amount: Optional[str] = None
    repaid_interest_penalty_amount: Optional[str] = None
    repaid_penalty_amount: Optional[str] = None
    repaid_principal_amount: Optional[str] = None
    rest_interest: Optional[str] = None
    rest_interest_penalty: Optional[str] = None
    rest_penalty: Optional[str] = None
    rest_principal: Optional[str] = None
