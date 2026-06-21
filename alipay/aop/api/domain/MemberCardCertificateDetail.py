#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardCertificateDetail(AlipayModel):
    direct_url: Optional[str] = None
    effect_time: Optional[str] = None
    expire_time: Optional[str] = None
    id: Optional[str] = None
    out_no: Optional[str] = None
    status: Optional[str] = None
    target: Optional[str] = None
    total_count: Optional[str] = None
    url: Optional[str] = None
    usage_count: Optional[str] = None
    user_mobile: Optional[str] = None
    value: Optional[str] = None
    verify_mode: Optional[str] = None
