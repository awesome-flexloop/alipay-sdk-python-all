#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskCustomerriskSendModel(AlipayModel):
    bank_card_no: Optional[str] = None
    business_license_no: Optional[str] = None
    cert_no: Optional[str] = None
    email_address: Optional[str] = None
    external_id: Optional[str] = None
    merch_name: Optional[str] = None
    mobile: Optional[str] = None
    mobile_ip: Optional[str] = None
    order_ip: Optional[str] = None
    pid: Optional[str] = None
    plat_account: Optional[str] = None
    process_code: Optional[str] = None
    smid: Optional[str] = None
    trade_no: Optional[str] = None
