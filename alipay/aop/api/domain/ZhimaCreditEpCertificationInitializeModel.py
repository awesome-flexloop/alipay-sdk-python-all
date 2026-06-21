#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCertificationInitializeModel(AlipayModel):
    alipay_account: Optional[str] = None
    certify_category: Optional[str] = None
    certify_return_url: Optional[str] = None
    customize_content: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    open_id: Optional[str] = None
    org_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    user_cert_no: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    user_type: Optional[str] = None
