#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsurancePayExtendParams import InsurancePayExtendParams
from alipay.aop.api.domain.SubsidyAmountParam import SubsidyAmountParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalTradeCreateandpayModel(AlipayModel):
    account_amount: Optional[str] = None
    alipay_user_id: Optional[str] = None
    callback_url: Optional[str] = None
    ch_info: Optional[str] = None
    chrg_bch_no: Optional[str] = None
    display_mode: Optional[str] = None
    extend_params: Optional[InsurancePayExtendParams] = None
    gmt_out_create: Optional[str] = None
    gmt_time_expire: Optional[str] = None
    gov_amount: Optional[str] = None
    industry: Optional[str] = None
    insurance_pay_scene: Optional[str] = None
    med_org_ord: Optional[str] = None
    open_id: Optional[str] = None
    order_type: Optional[str] = None
    org_no: Optional[str] = None
    other_amount: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_auth_no: Optional[str] = None
    pay_order_id: Optional[str] = None
    real_amount: Optional[str] = None
    request_content: Optional[str] = None
    result_notify_url: Optional[str] = None
    shop_id: Optional[str] = None
    store_id: Optional[str] = None
    subject: Optional[str] = None
    subsidy_amount_params: Optional[List[SubsidyAmountParam]] = None
    total_amount: Optional[str] = None
