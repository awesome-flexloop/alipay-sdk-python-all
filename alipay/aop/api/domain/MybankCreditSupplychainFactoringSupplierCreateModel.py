#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainFactoringSupplierCreateModel(AlipayModel):
    buyer_ip_id: Optional[str] = None
    buyer_ip_role_id: Optional[str] = None
    buyer_site: Optional[str] = None
    buyer_site_user_id: Optional[str] = None
    merchant_id: Optional[str] = None
    operator_name: Optional[str] = None
    rcv_account_type: Optional[str] = None
    seller_bank_acc: Optional[str] = None
    seller_bank_acc_name: Optional[str] = None
    seller_bank_branch_union_code: Optional[str] = None
    seller_bank_name: Optional[str] = None
    seller_contact_email: Optional[str] = None
    seller_contact_name: Optional[str] = None
    seller_contact_phone: Optional[str] = None
    seller_login_id: Optional[str] = None
    store_city: Optional[str] = None
    store_county: Optional[str] = None
    store_name: Optional[str] = None
    store_no: Optional[str] = None
    store_province: Optional[str] = None
    store_subject_cert_no: Optional[str] = None
    store_subject_name: Optional[str] = None
