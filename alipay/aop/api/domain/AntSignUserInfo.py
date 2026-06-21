#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CaSystemSignFile import CaSystemSignFile
from alipay.aop.api.domain.UserCertifyInfo import UserCertifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntSignUserInfo(AlipayModel):
    auto_sign: Optional[str] = None
    ca_system_sign_file_list: Optional[List[CaSystemSignFile]] = None
    order: Optional[str] = None
    our_corp: Optional[str] = None
    redirect_url: Optional[str] = None
    sign_user_type: Optional[str] = None
    signer_cert_number: Optional[str] = None
    signer_cert_type: Optional[str] = None
    signer_name: Optional[str] = None
    signer_name_style: Optional[str] = None
    user_certify_info: Optional[UserCertifyInfo] = None
