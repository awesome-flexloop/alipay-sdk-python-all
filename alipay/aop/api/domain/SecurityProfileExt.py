#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SecurityCertProfileExt import SecurityCertProfileExt
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SecurityProfileExt(AlipayModel):
    enc_style: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_disable: Optional[str] = None
    gmt_enable: Optional[str] = None
    gmt_modified: Optional[str] = None
    partner_id: Optional[str] = None
    req_dec_algo: Optional[str] = None
    req_dec_key: Optional[str] = None
    req_verify_algo: Optional[str] = None
    req_verify_key: Optional[str] = None
    res_dec_key: Optional[str] = None
    res_enc_algo: Optional[str] = None
    res_enc_key: Optional[str] = None
    res_sign_algo: Optional[str] = None
    res_sign_alias: Optional[str] = None
    res_sign_key: Optional[str] = None
    res_verify_alias: Optional[str] = None
    res_verify_key: Optional[str] = None
    sec_des: Optional[str] = None
    sec_id: Optional[str] = None
    security_cert_profile_ext: Optional[SecurityCertProfileExt] = None
    sign_style: Optional[str] = None
    status: Optional[str] = None
    sub_sec_id: Optional[str] = None
