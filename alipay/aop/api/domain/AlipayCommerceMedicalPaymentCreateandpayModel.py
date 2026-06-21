#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubsidyAmountParam import SubsidyAmountParam
from alipay.aop.api.domain.TradeExtendParams import TradeExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPaymentCreateandpayModel(AlipayModel):
    account_amount: Optional[str] = None
    alipay_user_id: Optional[str] = None
    call_url: Optional[str] = None
    extend_params: Optional[TradeExtendParams] = None
    gmt_expire_time: Optional[str] = None
    gmt_out_create: Optional[str] = None
    gov_amount: Optional[str] = None
    med_org_ord: Optional[str] = None
    merchant_name: Optional[str] = None
    open_id: Optional[str] = None
    org_no: Optional[str] = None
    other_amount: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_auth_no: Optional[str] = None
    pay_order_id: Optional[str] = None
    payment_city_code: Optional[str] = None
    real_amount: Optional[str] = None
    subsidy_amount_params: Optional[List[SubsidyAmountParam]] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
