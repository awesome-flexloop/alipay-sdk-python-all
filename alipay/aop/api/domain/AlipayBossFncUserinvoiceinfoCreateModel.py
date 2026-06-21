#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserMailInfoOrder import UserMailInfoOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncUserinvoiceinfoCreateModel(AlipayModel):
    accept_electronic: Optional[str] = None
    address: Optional[str] = None
    addressing: Optional[str] = None
    auto: Optional[str] = None
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    business_licence_url: Optional[str] = None
    hold: Optional[str] = None
    ip_role_id: Optional[str] = None
    open_account_permit_url: Optional[str] = None
    operator: Optional[str] = None
    operator_type: Optional[str] = None
    other_qualification_url: Optional[str] = None
    ou: Optional[str] = None
    tax_no: Optional[str] = None
    tax_payer_quali_valid: Optional[str] = None
    tax_payer_qualification: Optional[str] = None
    tax_qualification_url: Optional[str] = None
    tax_reg_cert_url: Optional[str] = None
    telephone: Optional[str] = None
    title: Optional[str] = None
    user_mail_info_order_list: Optional[List[UserMailInfoOrder]] = None
