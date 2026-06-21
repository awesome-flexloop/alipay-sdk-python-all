#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppServiceModifyModel(AlipayModel):
    schema_version: Optional[str] = None
    service_code: Optional[str] = None
    service_xml: Optional[str] = None
    template_type: Optional[str] = None
    user_service_delivery_type: Optional[str] = None
