#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApUserMailInfoOpenApiResponse import ApUserMailInfoOpenApiResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApUserInvoiceInfoOpenApiResponse(AlipayModel):
    accept_electronic: Optional[str] = None
    address: Optional[str] = None
    auto: Optional[str] = None
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    business_licence_url: Optional[str] = None
    creator: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    hold: Optional[str] = None
    id: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    last_modifier: Optional[str] = None
    open_account_permit_url: Optional[str] = None
    other_qualification_url: Optional[str] = None
    status: Optional[str] = None
    task_date: Optional[str] = None
    tax_no: Optional[str] = None
    tax_payer_qualification: Optional[str] = None
    tax_qualification_url: Optional[str] = None
    tax_reg_cert_url: Optional[str] = None
    taxpayer_quali_valid: Optional[str] = None
    telephone: Optional[str] = None
    title: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    type: Optional[str] = None
    user_mail_info_list: Optional[List[ApUserMailInfoOpenApiResponse]] = None
