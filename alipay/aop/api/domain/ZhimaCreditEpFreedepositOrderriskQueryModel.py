#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MachineInfo import MachineInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpFreedepositOrderriskQueryModel(AlipayModel):
    current_use_limit: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_cert_type: Optional[str] = None
    ep_name: Optional[str] = None
    first_rent_amount: Optional[str] = None
    lease_periods: Optional[str] = None
    machine_info_list: Optional[List[MachineInfo]] = None
    merchant_lease_order_no: Optional[str] = None
    need_pay_deposit_amount: Optional[str] = None
    order_no: Optional[str] = None
    pay_date: Optional[str] = None
    period_lease_amount: Optional[str] = None
    product_code: Optional[str] = None
    rec_address: Optional[str] = None
    rec_mobile: Optional[str] = None
    rec_name: Optional[str] = None
    remain_limit: Optional[str] = None
    total_amount: Optional[str] = None
