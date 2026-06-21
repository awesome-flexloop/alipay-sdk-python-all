#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MapParameter import MapParameter
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceivableConfirmOrder(AlipayModel):
    ar_no: Optional[str] = None
    ar_source: Optional[str] = None
    begin_date: Optional[str] = None
    business_recognize_ext: Optional[MapParameter] = None
    calc_factor: Optional[str] = None
    calc_method: Optional[str] = None
    calc_period: Optional[str] = None
    confirm_model: Optional[str] = None
    end_date: Optional[str] = None
    ext_info: Optional[List[MapParameter]] = None
    gmt_service: Optional[str] = None
    inst_id: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pd_code: Optional[str] = None
    pd_event_code: Optional[str] = None
    pd_source: Optional[str] = None
    receivable_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    receivable_type: Optional[str] = None
    source: Optional[str] = None
    user_source: Optional[str] = None
