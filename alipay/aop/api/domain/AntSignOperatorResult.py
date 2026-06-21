#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntSignOperatorResult(AlipayModel):
    auth_person_cert_name: Optional[str] = None
    auth_person_cert_no: Optional[str] = None
    auth_person_cert_type: Optional[str] = None
    authorize_time: Optional[str] = None
    authorized: Optional[str] = None
    email_address: Optional[str] = None
    fail_info: Optional[str] = None
    mobile_number: Optional[str] = None
    our_corp: Optional[str] = None
    sign_cert_name: Optional[str] = None
    sign_cert_no: Optional[str] = None
    sign_cert_type: Optional[str] = None
    sign_time: Optional[str] = None
    sign_user_id: Optional[str] = None
    status: Optional[str] = None
