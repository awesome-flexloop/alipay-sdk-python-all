#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchoolserviceBindModel(AlipayModel):
    biz_type: Optional[str] = None
    school_name: Optional[str] = None
    service_ids: Optional[str] = None
    source_type: Optional[str] = None
