#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MapParameter import MapParameter
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettlementBillCreateOrder(AlipayModel):
    ar_no: Optional[str] = None
    ar_source: Optional[str] = None
    business_period: Optional[str] = None
    business_period_offset: Optional[str] = None
    business_recognize_ext: Optional[MapParameter] = None
    exn_info: Optional[MapParameter] = None
    inst_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_account: Optional[str] = None
    payee_account_type: Optional[str] = None
    payer_account: Optional[str] = None
    payer_account_type: Optional[str] = None
    pd_code: Optional[str] = None
    pd_source: Optional[str] = None
    service_begin_date: Optional[str] = None
    service_end_date: Optional[str] = None
    settle_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    settle_basis: Optional[str] = None
    settle_rate: Optional[str] = None
    settlement_basic_type: Optional[str] = None
    settlement_type: Optional[str] = None
    sign_ip_role_id: Optional[str] = None
    source: Optional[str] = None
    time_zone: Optional[str] = None
    user_source: Optional[str] = None
