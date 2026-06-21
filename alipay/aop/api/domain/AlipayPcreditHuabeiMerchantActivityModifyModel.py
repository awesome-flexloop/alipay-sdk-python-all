#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HbMerchantInfo import HbMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiMerchantActivityModifyModel(AlipayModel):
    activity_name: Optional[str] = None
    aggr_id: Optional[str] = None
    amount_budget: Optional[str] = None
    benefit_activity_code: Optional[str] = None
    budget_warning_mail_list: Optional[str] = None
    budget_warning_mobile_list: Optional[str] = None
    budget_warning_money: Optional[str] = None
    end_time: Optional[str] = None
    fund_type: Optional[str] = None
    install_num_list: Optional[str] = None
    isv_id: Optional[str] = None
    max_money_limit: Optional[str] = None
    merchant_info: Optional[List[HbMerchantInfo]] = None
    min_money_limit: Optional[str] = None
    out_request_no: Optional[str] = None
    start_time: Optional[str] = None
    subsidy_scope: Optional[str] = None
