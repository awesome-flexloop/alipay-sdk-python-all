#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertifyConfig(AlipayModel):
    certify_biz_code: Optional[str] = None
    component_out_id: Optional[str] = None
    need_address: Optional[str] = None
    need_certify_id: Optional[str] = None
    need_gender: Optional[str] = None
    need_phone: Optional[str] = None
    need_user_nation: Optional[str] = None
    verify_channel: Optional[str] = None
