#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CPCommServices(AlipayModel):
    account: Optional[str] = None
    account_type: Optional[str] = None
    audit_desc: Optional[str] = None
    audit_status: Optional[str] = None
    category_name: Optional[str] = None
    external_address_scan_result: Optional[str] = None
    external_invoke_address: Optional[str] = None
    gmt_created: Optional[str] = None
    gmt_modified: Optional[str] = None
    next_action: Optional[str] = None
    qr_code_expires: Optional[str] = None
    qr_code_image: Optional[str] = None
    qr_code_type: Optional[str] = None
    service_expires: Optional[str] = None
    service_type: Optional[str] = None
    status: Optional[str] = None
