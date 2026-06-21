#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationCreditphoneOrderPreconsultModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    busi_level: Optional[str] = None
    cert_no: Optional[str] = None
    check_cert_no: Optional[str] = None
    freeze_amount: Optional[str] = None
    installment_numbers: Optional[str] = None
    isp_abbr_cn: Optional[str] = None
    item_name: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_name: Optional[str] = None
    mobile: Optional[str] = None
    province: Optional[str] = None
    request_no: Optional[str] = None
    spu_id: Optional[str] = None
    total_bonus: Optional[str] = None
    user_name: Optional[str] = None
