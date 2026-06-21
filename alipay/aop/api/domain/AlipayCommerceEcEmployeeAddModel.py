#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEmployeeAddModel(AlipayModel):
    accounting_entity_ids: Optional[str] = None
    create_share_code: Optional[str] = None
    department_ids: Optional[str] = None
    employee_cert_no: Optional[str] = None
    employee_cert_type: Optional[str] = None
    employee_email: Optional[str] = None
    employee_mobile: Optional[str] = None
    employee_name: Optional[str] = None
    employee_no: Optional[str] = None
    encrypt_cert_no: Optional[str] = None
    encrypt_mobile: Optional[str] = None
    enterprise_id: Optional[str] = None
    free_sign_token: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    iot_check_type: Optional[str] = None
    iot_vid: Optional[str] = None
    label_names: Optional[str] = None
    profiles: Optional[str] = None
    role_list: Optional[str] = None
    sign_return_url: Optional[str] = None
    sign_url_carry_info: Optional[str] = None
    withholding_sign_str: Optional[str] = None
