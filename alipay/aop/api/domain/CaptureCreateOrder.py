#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MapParameter import MapParameter
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaptureCreateOrder(AlipayModel):
    ar_no: Optional[str] = None
    ar_source: Optional[str] = None
    business_recognize_ext: Optional[MapParameter] = None
    capture_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    capture_date: Optional[str] = None
    ext_info: Optional[List[MapParameter]] = None
    inst_id: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pd_code: Optional[str] = None
    pd_source: Optional[str] = None
    source: Optional[str] = None
    user_source: Optional[str] = None
