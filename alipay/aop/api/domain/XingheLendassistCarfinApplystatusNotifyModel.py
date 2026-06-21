#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarfinLendServiceInfo import CarfinLendServiceInfo
from alipay.aop.api.domain.CarfinStatusNotifyOther import CarfinStatusNotifyOther
from alipay.aop.api.domain.Credit import Credit
from alipay.aop.api.domain.SupplementCategoryInfo import SupplementCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinApplystatusNotifyModel(AlipayModel):
    apply_no: Optional[str] = None
    company_info_completed: Optional[str] = None
    credit_amt: Optional[str] = None
    credit_amt_expire_date: Optional[str] = None
    credit_list: Optional[List[Credit]] = None
    current_status: Optional[str] = None
    cust_status: Optional[str] = None
    fin_drawdown_no: Optional[str] = None
    fin_org: Optional[str] = None
    fund_rate: Optional[str] = None
    identity_verified: Optional[str] = None
    loan_amt: Optional[str] = None
    loan_date: Optional[str] = None
    loan_rate: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    merged_approval_flag: Optional[str] = None
    mortgage_rate: Optional[str] = None
    org_drawdown_no: Optional[str] = None
    other: Optional[CarfinStatusNotifyOther] = None
    out_apply_no: Optional[str] = None
    refuse_code: Optional[str] = None
    refuse_msg: Optional[str] = None
    repay_type: Optional[str] = None
    service_fee_rate: Optional[str] = None
    service_info: Optional[CarfinLendServiceInfo] = None
    status: Optional[str] = None
    supplement_category_list: Optional[List[SupplementCategoryInfo]] = None
    supplement_info_flag: Optional[str] = None
    supplement_reason: Optional[str] = None
    support_lend_before_mortgage: Optional[str] = None
    user_tier: Optional[str] = None
    valuate_price: Optional[str] = None
