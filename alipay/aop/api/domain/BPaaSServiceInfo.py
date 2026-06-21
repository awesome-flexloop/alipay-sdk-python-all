#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPaaSServiceInfo(AlipayModel):
    demo_link: Optional[str] = None
    doc_link: Optional[str] = None
    if_sign: Optional[str] = None
    open_type: Optional[str] = None
    service_code: Optional[str] = None
    service_id: Optional[str] = None
    service_name: Optional[str] = None
    service_type: Optional[str] = None
    service_version: Optional[str] = None
    slogan: Optional[str] = None
