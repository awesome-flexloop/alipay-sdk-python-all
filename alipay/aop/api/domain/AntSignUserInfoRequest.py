#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CaSystemSignFileRequest import CaSystemSignFileRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntSignUserInfoRequest(AlipayModel):
    auth_signer_cert_number: Optional[str] = None
    auth_signer_cert_type: Optional[str] = None
    auth_signer_name: Optional[str] = None
    authorized: Optional[str] = None
    auto_sign: Optional[str] = None
    ca_system_sign_file_request_list: Optional[List[CaSystemSignFileRequest]] = None
    email: Optional[str] = None
    mobile: Optional[str] = None
    order: Optional[str] = None
    our_corp: Optional[str] = None
    send_link_flag: Optional[str] = None
    sign_sub_type: Optional[str] = None
    sign_user_id: Optional[str] = None
    sign_user_type: Optional[str] = None
    signer_cert_number: Optional[str] = None
    signer_cert_type: Optional[str] = None
    signer_name: Optional[str] = None
