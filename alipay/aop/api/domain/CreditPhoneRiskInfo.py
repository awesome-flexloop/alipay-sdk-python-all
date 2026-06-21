#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPhoneRiskInfo(AlipayModel):
    acc_time: Optional[str] = None
    branch_company: Optional[str] = None
    cert_no: Optional[str] = None
    contract_reg_cust_flag: Optional[str] = None
    merchant_addr: Optional[str] = None
    merchant_city: Optional[str] = None
    merchant_district: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_province: Optional[str] = None
    monetary_6m: Optional[str] = None
    net_age: Optional[str] = None
    operator_id: Optional[str] = None
    service_accept_time: Optional[str] = None
    sub_alipay_account: Optional[str] = None
    sub_pid: Optional[str] = None
    user_name: Optional[str] = None
    user_province: Optional[str] = None
