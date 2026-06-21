#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchoolserviceModifyModel(AlipayModel):
    content_id: Optional[str] = None
    name: Optional[str] = None
    out_service_id: Optional[str] = None
    school_name: Optional[str] = None
    service_app_id: Optional[str] = None
    service_id: Optional[str] = None
    source_type: Optional[str] = None
    url: Optional[str] = None
