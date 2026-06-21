#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenLogisticsDigestDTO(AlipayModel):
    auth_code: Optional[str] = None
    auth_type: Optional[str] = None
    carrier_company_code: Optional[str] = None
    carrier_company_name: Optional[str] = None
    logistics_company_code: Optional[str] = None
    logistics_company_name: Optional[str] = None
    logistics_mail_no: Optional[str] = None
    logistics_no: Optional[str] = None
    logistics_status: Optional[str] = None
    reserve_end_time: Optional[str] = None
    reserve_start_time: Optional[str] = None
