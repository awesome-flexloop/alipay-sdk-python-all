#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApplyAttatchmentVO import ApplyAttatchmentVO
from alipay.aop.api.domain.BidDetailVO import BidDetailVO
from alipay.aop.api.domain.CreditPayMoneyVO import CreditPayMoneyVO
from alipay.aop.api.domain.EnterpriseCustomerInfoVO import EnterpriseCustomerInfoVO
from alipay.aop.api.domain.IndividualCustomerInfoVO import IndividualCustomerInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeGuarletterApplyCreateModel(AlipayModel):
    apply_amt: Optional[CreditPayMoneyVO] = None
    apply_attatchments: Optional[ApplyAttatchmentVO] = None
    apply_time: Optional[str] = None
    apply_user_info: Optional[EnterpriseCustomerInfoVO] = None
    apply_user_public_key: Optional[str] = None
    beneficiary_user_info: Optional[EnterpriseCustomerInfoVO] = None
    bid_detail: Optional[BidDetailVO] = None
    encrypted: Optional[str] = None
    guar_end_date: Optional[str] = None
    guar_start_date: Optional[str] = None
    guar_valid_days: Optional[str] = None
    operator_user_info: Optional[IndividualCustomerInfoVO] = None
    request_id: Optional[str] = None
    scheme_ar_no: Optional[str] = None
