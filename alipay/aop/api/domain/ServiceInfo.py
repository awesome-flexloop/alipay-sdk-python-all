#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceInfo(AlipayModel):
    alipay_url: Optional[str] = None
    audit_status: Optional[str] = None
    biz_source: Optional[str] = None
    detail_desc: Optional[str] = None
    granularity_type: Optional[str] = None
    key_words: Optional[str] = None
    logo: Optional[str] = None
    major_status: Optional[str] = None
    ref_app_id: Optional[str] = None
    ref_service_code: Optional[str] = None
    service_code: Optional[str] = None
    service_name: Optional[str] = None
    simple_desc: Optional[str] = None
    supplier_id: Optional[str] = None
    supplier_type: Optional[str] = None
